# Guía de Estudio y Defensa Técnica — Alza

**Proyecto formativo · Tecnólogo en Análisis y Desarrollo de Software (SENA)**
**Autor:** Erick Santiago Tamayo Garcia · **Versión:** 1.0 · diciembre de 2026

Esta guía reúne lo que hay que dominar para defender el proyecto ante el jurado: qué problema resuelve, cómo está construido, cómo se protege y por qué se tomó cada decisión. El guion paso a paso de la demo está en [16 · Guion de demostración](16-guion-demostracion-sustentacion.md); aquí está el *porqué* detrás de cada paso.

---

## 1. Ficha técnica

| Aspecto | Resumen |
|---|---|
| Problema | En el piso de un BPO los cambios llegan por chat, voz o correo y nadie sabe quién los leyó; la ayuda al supervisor se pide alzando la mano o por chat general, sin orden ni registro |
| Solución | Aplicación web en tiempo real con dos funciones: **comunicados con confirmación de lectura auditable** y **cola de ayuda con un único responsable y chat** hasta resolver |
| Usuarios | Agente, supervisor y administrador (sin registro abierto) |
| Frontend | React 19 + Vite 8, Socket.IO client, CSS con variables (tema claro y oscuro) |
| Backend | Node.js 26 · Express 5 (`api`), Socket.IO 4 (`gateway`), BullMQ 6 (`worker`), validación con zod 4 |
| Datos | PostgreSQL 17 (10 tablas, triggers, permisos mínimos) y Redis 8 (caché, colas, presencia, pub/sub) |
| Infraestructura | Docker Compose en local, minikube, y AWS (EKS + RDS) con Terraform y Kustomize |
| Calidad | 50 pruebas automáticas con Vitest contra PostgreSQL y Redis reales; ESLint; CI en GitHub Actions |
| Alcance documentado | 26 RF, 21 RNF, 24 historias de usuario, 20 casos de uso, 21 reglas de negocio |

## 2. Arquitectura en un minuto

![Arquitectura por capas](diagramas/arquitectura-capas.png)

- **Cuatro capas:** presentación (React), borde (Nginx), aplicación (tres servicios Node) y datos (PostgreSQL y Redis). Ver [02 · Arquitectura](02-arquitectura-software-c4-y-backend.md).
- **¿Por qué tres servicios y no uno?** Cada uno escala y falla por separado: la `api` atiende peticiones cortas, el `gateway` mantiene miles de conexiones abiertas y el `worker` hace trabajo programado. Si el worker se cae, la app sigue funcionando y los recordatorios se reconcilian después.
- **Comunicación entre servicios:** la `api` no le habla directamente al `gateway`; publica el evento en Redis y el adaptador de Socket.IO lo entrega a las salas correctas en cualquier réplica.

## 3. Capas de seguridad (defensa en profundidad)

![Capas de seguridad](diagramas/capas-seguridad.png)

| Capa | Qué hay que saber explicar | Archivo para mostrar |
|---|---|---|
| 1 · Red e infraestructura | La base no tiene IP pública y solo acepta conexiones del clúster; los contenedores corren sin root y con disco de solo lectura; CI entra a AWS con OIDC, sin llaves guardadas | `deploy/terraform/demo/rds.tf`, `deploy/k8s/base/api.yaml` |
| 2 · Borde | Todo sale de un mismo origen, por eso no se abre CORS; la CSP impide cargar scripts de terceros y `frame-ancestors 'none'` evita el clickjacking | `deploy/docker/nginx.conf` |
| 3 · Identidad | bcrypt con 10 rondas; si el correo no existe se compara contra un hash falso para que el tiempo de respuesta no lo delate; JWT de 8 h con algoritmo fijo; 10 intentos por minuto | `apps/api/src/services/auth.js` |
| 4 · Autorización | El rol nunca viene del cliente: se lee de la base en cada petición a partir del `sub` del token. Un recurso de otro equipo responde 404, no 403, para no revelar que existe | `packages/shared/src/scope.js` |
| 5 · Datos | Aunque alguien tuviera la contraseña de la aplicación, no podría borrar ni cambiar una confirmación: el rol no tiene permiso y un trigger lo rechaza incluso al dueño de la base | `db/migrations/001_initial_schema.sql` |

El estado real de cada control (qué está completo, qué es parcial y qué falta) está en [05 · Políticas de seguridad, sección 9](05-politicas-seguridad-resiliencia-y-calidad.md#9-estado-real-de-los-controles). Conviene conocer los pendientes: el jurado valora más reconocer un límite que esconderlo.

## 4. Las reglas que no se pueden romper

| Regla | Cómo se garantiza | Por qué ahí |
|---|---|---|
| Una solicitud activa por agente | Índice único parcial en `help_requests (agent_id) WHERE status IN ('pending','in_progress')` | Dos clics rápidos llegan a la vez; solo la base puede impedir el duplicado sin carreras |
| Una solicitud la atiende un solo supervisor | `UPDATE … WHERE status = 'pending'`: PostgreSQL bloquea la fila y el segundo supervisor actualiza 0 filas y recibe 409 | Sin candados en Redis: la base ya resuelve la concurrencia |
| La prioridad no la decide el agente | El servidor la calcula según el tipo (cliente difícil 3, aprobación 2, duda 1) y zod rechaza el campo si llega | Un agente no puede «colarse» en la cola |
| Solo conversan el agente y quien tomó la solicitud, y solo mientras está en atención | `INSERT … SELECT … WHERE status = 'in_progress' AND (agent_id | claimed_by) = usuario` | La verificación y la escritura son una sola sentencia: no hay ventana entre comprobar y guardar |
| Una confirmación es para siempre | Permisos `SELECT, INSERT` y triggers contra `UPDATE`, `DELETE` y `TRUNCATE` | Es la evidencia de que el agente leyó el cambio |
| Un comunicado publicado no se edita | Trigger que rechaza cambiar título, cuerpo, prioridad, autor o fecha de publicación | Si cambiara, la confirmación ya no probaría qué se leyó |

## 5. Tiempo real

- **Tecnología:** Socket.IO sobre WebSocket, con reconexión automática. El navegador se autentica en el *handshake* con el mismo JWT de la API.
- **Salas:** `user:{id}` (avisos personales), `team:{id}` (agentes del equipo) y `team:{id}:supervisors`. El servidor decide a qué salas entra cada socket; el cliente no puede pedir otras.
- **Eventos:**

| Evento | Cuándo | Lo recibe |
|---|---|---|
| `announcement:new` / `announcement:published` | Se publica un comunicado | Los agentes destinatarios / el autor y los supervisores |
| `announcement:acknowledged` | Un agente confirma | Autor y supervisores del equipo (el porcentaje sube en vivo) |
| `announcement:reminder` | El worker recuerda un crítico sin confirmar | El agente que falta |
| `help:created`, `help:claimed`, `help:resolved` | Cambia el estado de una solicitud | Supervisores del equipo y el agente |
| `help:replied` | Un mensaje nuevo en el chat | Supervisores del equipo y el agente |
| `presence:changed` | Un agente se conecta o desconecta | Supervisores del equipo |

- **Si se cae la conexión:** el indicador cambia a «Reconectando», Socket.IO reintenta y, al volver, la vista recarga su estado por REST. Nada se pierde porque la verdad está en PostgreSQL, no en el socket.

## 6. Pruebas y CI/CD

- **50 pruebas automáticas** (Vitest) que levantan la app real contra una base y un Redis de prueba: autenticación, autorización por equipo, toma concurrente (10 peticiones simultáneas, exactamente 1 gana), auditoría inmutable, inyección SQL tratada como texto, caché, recordatorios y reconciliación.
- **CI (`ci.yml`):** en cada push ejecuta lint, pruebas y build del frontend, y valida Terraform y los manifiestos de Kustomize.
- **Imágenes (`images.yml`):** construye y publica las imágenes en GHCR.
- **Despliegue (`deploy.yml`):** manual, con aprobación en el Environment `demo` y credenciales temporales por OIDC.
- Detalle en [14 · Plan y reporte de pruebas](14-plan-y-reporte-de-pruebas-iso25010.md).

## 7. Banco de preguntas para la sustentación

### Arquitectura y decisiones

**P1. ¿Por qué Node.js y no Java o Python?** El problema es de muchas conexiones abiertas con poco cálculo; el modelo de eventos de Node atiende miles de sockets con poca memoria y permite usar el mismo lenguaje en el frontend y el backend.

**P2. ¿Por qué PostgreSQL y no MongoDB?** Las reglas críticas (una solicitud activa, toma atómica, auditoría inmutable) dependen de transacciones, índices únicos parciales, permisos por columna y triggers. Un modelo relacional las garantiza en la base y no solo en el código.

**P3. ¿Para qué sirve Redis si ya tienen PostgreSQL?** Para lo efímero y rápido: caché, conteo de intentos, presencia, colas de BullMQ y el canal pub/sub entre réplicas. Si Redis se pierde, todo se reconstruye desde PostgreSQL.

**P4. ¿Por qué Socket.IO y no consultar la API cada pocos segundos?** Con 100 agentes consultando cada 5 s serían 1 200 peticiones por minuto casi siempre vacías. Con WebSocket el servidor avisa solo cuando algo cambia.

### Seguridad

**P5. ¿Cómo evitan la inyección SQL?** Todas las consultas van parametrizadas (`$1, $2…`); el texto del usuario nunca se concatena en el SQL. Hay una prueba que envía una inyección y verifica que se guarda como texto.

**P6. ¿Cómo guardan las contraseñas?** Con bcrypt y 10 rondas: un hash lento y con sal propia. Nunca en texto plano y nunca en los logs.

**P7. ¿Qué pasa si un agente modifica el token para hacerse administrador?** El token solo contiene el id del usuario y está firmado; si se altera, la firma no coincide y se rechaza. Además, el rol nunca se lee del token: se consulta en la base en cada petición.

**P8. Si desactivan a un usuario, ¿cuánto tarda en perder el acceso?** De inmediato: la siguiente petición falla porque el estado se consulta en cada una, la caché de su alcance se invalida y su socket se cierra.

**P9. ¿Por qué el token va en `sessionStorage` y no en una cookie?** Permite una sesión distinta por pestaña (útil para la demo con varios roles) y evita ataques CSRF. El riesgo de XSS se mitiga con React, que escapa el contenido, y con una CSP estricta.

**P10. ¿Qué es la defensa en profundidad en su proyecto?** Cinco capas que repiten controles: red, borde, identidad, autorización y datos. El ejemplo más claro: la confirmación de lectura está protegida en la interfaz, en la API, por permisos de la base y por triggers.

**P11. ¿Aplica PCI-DSS?** No: Alza no trata pagos ni datos de tarjetas. Sí aplica la Ley 1581 de 2012 de protección de datos personales, documentada en el 05.

### Reglas de negocio y concurrencia

**P12. ¿Qué pasa si dos supervisores pulsan «Tomar» al mismo tiempo?** PostgreSQL bloquea la fila durante el primer `UPDATE`; el segundo espera, vuelve a evaluar `status = 'pending'`, ya no se cumple y responde 409 «Otro supervisor ya tomó esta solicitud».

**P13. ¿Cómo funciona el chat?** Solo existe mientras la solicitud está «En atención». Cada mensaje se guarda con un `INSERT` que verifica en la misma sentencia que quien escribe es el agente o el supervisor que la tomó, y se emite `help:replied` para que la otra parte lo vea en vivo. Al resolver, el chat queda cerrado.

**P14. ¿Cómo garantizan que un agente no ignore un comunicado crítico?** El worker programa recordatorios con el intervalo que eligió el supervisor hasta que el agente confirme o se agoten las rondas. Si Redis pierde los trabajos, el reconciliador los recrea cada 60 s desde PostgreSQL.

**P15. ¿Pueden borrar una confirmación por error?** No. La aplicación no tiene permiso de `DELETE` sobre esa tabla y un trigger lo impide incluso al dueño de la base.

### Calidad y despliegue

**P16. ¿Cómo prueban la concurrencia?** Una prueba lanza 10 tomas simultáneas de la misma solicitud y verifica que exactamente una gana y nueve reciben 409.

**P17. ¿Cuánto cuesta tenerlo en AWS?** La demo se crea y se destruye el mismo día; con AWS Budgets y alertas el gasto queda por debajo de 30 USD. Detalle en [17 · Diseño técnico y costos](17-diseno-tecnico-y-costos.md).

**P18. ¿Qué pasa si se cae una réplica de la API?** Kubernetes mantiene dos réplicas de `api` y `gateway`; el Service envía el tráfico a la sana mientras se recrea la otra.

**P19. ¿Qué mejorarían con más tiempo?** Copias de seguridad y Multi-AZ en la base, segundo factor de autenticación, registro de auditoría de acciones del administrador y escaneo de dependencias en CI. Están listados como pendientes en el 05 y en la hoja «Alcance futuro» de la matriz.

**P20. ¿Cómo aseguran que la documentación corresponde al código?** Los diagramas del modelo, la matriz, las historias de usuario, los manuales y la presentación se generan con scripts desde fuentes del repositorio; si el código cambia, se regeneran.

## 8. Resumen para el día de la presentación

- **Una frase:** «Alza conecta el piso de operaciones en tiempo real: los comunicados quedan confirmados con evidencia y la ayuda llega con un responsable y un chat hasta resolver.»
- **Tres cifras:** 50 pruebas automáticas, 5 capas de seguridad, 0 confirmaciones modificables.
- **Dos demos que convencen:** dos supervisores tomando la misma solicitud a la vez (solo uno gana) y el intento de borrar una confirmación desde la base (la base lo rechaza).
- **Un límite honesto:** la demo no tiene copias de seguridad ni alta disponibilidad de la base por costo; la política para producción está escrita.
