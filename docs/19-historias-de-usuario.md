# Historias de usuario — Alza

**Proyecto:** Alza, plataforma interna para el piso de operaciones de un BPO
**Versión del documento:** 1.0 · **Fecha:** 23/11/2026
**Relación:** cada historia enlaza con los requisitos de [01 · Especificación de requerimientos](01-especificacion-requerimientos-ieee830.md), los casos de uso de [10 · Casos de uso](10-casos-de-uso.md) y las pruebas de [07 · Reglas de negocio y pruebas](07-reglas-de-negocio-y-pruebas.md). La versión en hoja de cálculo está en [Historias_de_usuario_Alza.xlsx](requerimientos/Historias_de_usuario_Alza.xlsx): una fila por historia y otra hoja con una fila por criterio de aceptación (Dado / Cuando / Entonces). La matriz de requerimientos también la incluye, cruzada con RF, casos de uso y pruebas.

---

## 1. Convenciones

| Campo | Significado |
|---|---|
| **Formato** | *Como* [rol], *quiero* [acción] *para* [beneficio]. |
| **Criterios de aceptación** | Escenarios en Gherkin (Dado / Cuando / Entonces). Una historia está terminada cuando todos sus escenarios se cumplen. |
| **Prioridad (MoSCoW)** | **Must** = imprescindible para salir a producción (equivale a «Alta» en el SRS) · **Should** = importante (equivale a «Media») · **Could** = deseable (equivale a «Baja»). |
| **Puntos de historia** | Esfuerzo relativo en la escala de Fibonacci (1, 2, 3, 5, 8, 13). Se derivan de las horas referenciales de la matriz: 1 ≈ hasta 2 h, 2 ≈ 3–4 h, 3 ≈ 5–6 h, 5 ≈ 8–10 h, 8 ≈ 12–14 h. |
| **Estado** | **Hecha** = implementada y con criterios verificados por pruebas automáticas o por verificación manual documentada en [14 · Plan y reporte de pruebas](14-plan-y-reporte-de-pruebas-iso25010.md). |

### 1.1. Personas de referencia

Los escenarios usan los datos de ejemplo de `db/src/seed.js`, para poder repetirlos en la demo.

| Persona | Rol | Equipo / campaña |
|---|---|---|
| Andrés Felipe Morales | Administrador | — |
| Laura Valentina Gómez | Supervisora | Retención (Telecomunicaciones Andina) |
| Julián Andrés Herrera | Supervisor | Soporte técnico (Telecomunicaciones Andina) |
| Paola Andrea Castaño | Supervisora | Tarjetas (Banco del Valle) |
| Santiago Ramírez, Daniela Ospina, Camilo Rincón | Agentes | Retención |

### 1.2. Definición de terminado (DoD)

Una historia pasa a **Hecha** cuando:

1. El código está en la rama principal, pasa ESLint y la integración continua.
2. Las reglas que no se pueden romper están en el servidor o en PostgreSQL, no solo en la interfaz.
3. Existe al menos una prueba automática por escenario de negocio, o una verificación manual registrada si el escenario es solo visual.
4. Los textos de la interfaz están en español y la vista funciona en tema claro, tema oscuro y en celular.
5. La documentación (SRS, casos de uso y matriz) refleja el cambio.

---

## 2. Mapa de historias (backlog por épica)

| Épica | Historias | Puntos |
|---|---|---:|
| **E1. Acceso** | HU-01, HU-02 | 6 |
| **E2. Administración** | HU-03 a HU-09 | 18 |
| **E3. Comunicados** | HU-10 a HU-15 | 30 |
| **E4. Cola de ayuda** | HU-16 a HU-21 | 25 |
| **E5. Supervisión e interfaz** | HU-22 a HU-24 | 13 |
| **Total** | **24 historias** | **92** |

| ID | Historia | Rol | Prioridad | Puntos | RF | CU | Estado |
|---|---|---|---|---:|---|---|---|
| HU-01 | Iniciar sesión según mi rol | Usuario | Must | 5 | RF-01, RF-03 | CU-01 | Hecha |
| HU-02 | Cerrar sesión | Usuario | Must | 1 | RF-02 | CU-02 | Hecha |
| HU-03 | Crear usuarios | Administrador | Must | 3 | RF-04 | CU-15 | Hecha |
| HU-04 | Editar usuarios | Administrador | Must | 3 | RF-05 | CU-15 | Hecha |
| HU-05 | Desactivar y reactivar usuarios | Administrador | Must | 2 | RF-06 | CU-16 | Hecha |
| HU-06 | Buscar y filtrar usuarios | Administrador | Should | 2 | RF-07 | CU-15 | Hecha |
| HU-07 | Gestionar campañas | Administrador | Must | 2 | RF-08 | CU-17 | Hecha |
| HU-08 | Gestionar equipos | Administrador | Must | 3 | RF-09 | CU-18 | Hecha |
| HU-09 | Asignar supervisores a un equipo | Administrador | Must | 3 | RF-10 | CU-19 | Hecha |
| HU-10 | Publicar un comunicado | Supervisor | Must | 8 | RF-11 | CU-07 | Hecha |
| HU-11 | Publicar solo dentro de mi alcance | Responsable de la operación | Must | 3 | RF-12 | CU-07 | Hecha |
| HU-12 | Recibir comunicados al instante | Agente | Must | 5 | RF-13 | CU-03 | Hecha |
| HU-13 | Confirmar que leí un comunicado | Agente | Must | 3 | RF-14 | CU-04 | Hecha |
| HU-14 | Seguir quién confirmó | Supervisor | Must | 3 | RF-15 | CU-08 | Hecha |
| HU-15 | Recordatorios de comunicados críticos | Supervisor | Must | 8 | RF-16 | CU-13 | Hecha |
| HU-16 | Levantar la mano | Agente | Must | 5 | RF-17, RF-18 | CU-05 | Hecha |
| HU-17 | Ver la cola de ayuda ordenada | Supervisor | Must | 5 | RF-19, RF-23 | CU-10 | Hecha |
| HU-18 | Tomar una solicitud sin duplicar la atención | Supervisor | Must | 5 | RF-20 | CU-11 | Hecha |
| HU-19 | Resolver una solicitud y medir tiempos | Supervisor | Must | 2 | RF-21 | CU-12 | Hecha |
| HU-20 | Seguir el estado de mi solicitud | Agente | Should | 3 | RF-22, RF-23 | CU-06 | Hecha |
| HU-21 | Conversar mientras me atienden | Agente y supervisor | Should | 5 | RF-26 | CU-20 | Hecha |
| HU-22 | Ver quién de mi equipo está conectado | Supervisor | Should | 5 | RF-24 | CU-09 | Hecha |
| HU-23 | Buscar escribiendo en los selectores | Usuario | Should | 3 | RF-25 | CU-07, CU-15, CU-18 | Hecha |
| HU-24 | Interfaz cómoda para turnos largos | Usuario | Should | 5 | RNF-14, RNF-16, RNF-17 | — | Hecha |

---

## 3. E1. Acceso

### HU-01. Iniciar sesión según mi rol

> **Como** usuario de Alza, **quiero** entrar con mi correo y mi contraseña **para** ver solo las páginas que corresponden a mi rol.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 5 | RF-01, RF-03 · RNF-01, RNF-02, RNF-03 | CU-01 | RN-04 | PA-01, PA-02, PA-03, PA-04 |

```gherkin
Característica: Inicio de sesión

  Escenario: Credenciales correctas
    Dado que Laura es supervisora activa
    Cuando inicia sesión con "laura.gomez@floorhub.com" y su contraseña
    Entonces ve la vista de supervisor
    Y su sesión dura 8 horas

  Escenario: Mismo mensaje para cualquier credencial inválida
    Cuando alguien inicia sesión con un correo inexistente
    O con una contraseña incorrecta
    O con un usuario desactivado
    Entonces ve "Correo o contraseña incorrectos" en los tres casos

  Escenario: Demasiados intentos
    Cuando se superan 10 intentos en un minuto desde la misma IP o con el mismo correo
    Entonces ve "Demasiados intentos. Espera un minuto."

  Escenario: Una sesión por ventana
    Dado que Laura inició sesión en una pestaña
    Cuando Daniela inicia sesión en otra pestaña del mismo navegador
    Entonces cada pestaña conserva su propia sesión
```

### HU-02. Cerrar sesión

> **Como** usuario, **quiero** cerrar mi sesión **para** que nadie use mi cuenta cuando dejo el puesto.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 1 | RF-02 | CU-02 | — | Verificación manual (14) |

```gherkin
Característica: Cierre de sesión

  Escenario: Cerrar la sesión de la ventana actual
    Dado que Daniela tiene la sesión abierta
    Cuando pulsa "Salir" en la barra superior
    Entonces vuelve a la pantalla de inicio de sesión
    Y la ventana ya no guarda su token
    Y su conexión en vivo se cierra
```

---

## 4. E2. Administración

### HU-03. Crear usuarios

> **Como** administrador, **quiero** crear las cuentas del personal con su rol y su equipo **para** que cada persona entre con los permisos correctos sin un registro abierto.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 3 | RF-04 · RNF-01 | CU-15 | RN-01, RN-02, RN-03 | PA-07, PD-05 |

```gherkin
Característica: Alta de usuarios

  Escenario: Crear un agente
    Dado que Andrés es administrador
    Cuando crea a "Camila Torres" con rol agente en el equipo "Retención"
    Y una contraseña de 8 a 72 caracteres
    Entonces ve "Usuario creado"
    Y la respuesta no incluye el hash de la contraseña

  Escenario: Correo repetido
    Dado que ya existe "daniela.ospina@floorhub.com"
    Cuando Andrés crea otro usuario con "Daniela.Ospina@Alza.com"
    Entonces ve "Ya existe un registro con esos datos"

  Escenario: Rol y equipo incoherentes
    Cuando Andrés crea un agente sin equipo
    O un supervisor con equipo
    Entonces ve "Los datos no cumplen las reglas del sistema"
```

### HU-04. Editar usuarios

> **Como** administrador, **quiero** cambiar el nombre, el rol, el equipo o la contraseña de un usuario **para** mantener el directorio al día cuando alguien cambia de puesto.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 3 | RF-05 | CU-15 | RN-03 | PD-02, PD-05 |

```gherkin
Característica: Edición de usuarios

  Escenario: Mover a un agente de equipo
    Cuando Andrés cambia a Camilo del equipo "Retención" a "Soporte técnico"
    Entonces ve "Usuario actualizado"
    Y Camilo empieza a recibir los comunicados de "Soporte técnico"

  Escenario: Contraseña vacía al editar
    Cuando Andrés guarda los cambios de Camilo con la contraseña vacía
    Entonces la contraseña de Camilo no cambia

  Escenario: Usuario inexistente o edición vacía
    Cuando Andrés envía una edición sin campos
    Entonces el sistema responde 400 "empty_update"
    Cuando edita un usuario que no existe
    Entonces el sistema responde 404
```

### HU-05. Desactivar y reactivar usuarios

> **Como** administrador, **quiero** desactivar a quien deja la empresa en lugar de borrarlo **para** cortar su acceso al instante sin perder su historial de confirmaciones y solicitudes.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 2 | RF-06 · RNF-02, RNF-08 | CU-16 | RN-04 | PA-06 |

```gherkin
Característica: Activación de usuarios

  Escenario: Desactivar corta el acceso de inmediato
    Dado que Santiago tiene la sesión abierta
    Cuando Andrés lo desactiva
    Entonces el token de Santiago deja de funcionar
    Y su conexión en vivo se cierra
    Y sus confirmaciones anteriores siguen en el historial

  Escenario: Reactivar
    Cuando Andrés reactiva a Santiago
    Entonces Santiago puede volver a iniciar sesión
```

### HU-06. Buscar y filtrar usuarios

> **Como** administrador, **quiero** buscar usuarios por nombre, correo o equipo y filtrar por rol **para** encontrar a una persona entre cientos sin recorrer toda la lista.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Should | 2 | RF-07 · RNF-15 | CU-15 | — | Verificación manual (14) |

```gherkin
Característica: Búsqueda de usuarios

  Escenario: La búsqueda ignora tildes y mayúsculas
    Cuando Andrés escribe "munoz" en el buscador
    Entonces aparece "Valentina Muñoz"

  Escenario: Filtrar por rol
    Cuando Andrés filtra por el rol "Supervisor"
    Entonces solo ve supervisores
```

### HU-07. Gestionar campañas

> **Como** administrador, **quiero** crear, renombrar, activar y desactivar campañas **para** reflejar los clientes que atiende el BPO.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 2 | RF-08 · RNF-08 | CU-17 | — | PD-01, PD-02 |

```gherkin
Característica: Campañas

  Escenario: Crear y desactivar una campaña
    Cuando Andrés crea la campaña "Seguros Pacífico"
    Entonces ve "Campaña creada" y aparece en el listado
    Cuando la desactiva
    Entonces la campaña queda inactiva pero no se borra
```

### HU-08. Gestionar equipos

> **Como** administrador, **quiero** crear equipos dentro de una campaña **para** organizar a los agentes como trabajan en el piso.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 3 | RF-09 | CU-18 | RN-05 | PD-03 |

```gherkin
Característica: Equipos

  Escenario: Crear un equipo en una campaña
    Cuando Andrés crea el equipo "Cobranza" en "Banco del Valle"
    Entonces ve "Equipo creado"
    Y el listado muestra el equipo con sus supervisores

  Escenario: Nombre repetido en la misma campaña
    Dado que "Banco del Valle" ya tiene el equipo "Tarjetas"
    Cuando Andrés crea otro "Tarjetas" en esa campaña
    Entonces ve "Ya existe un registro con esos datos"
```

### HU-09. Asignar supervisores a un equipo

> **Como** administrador, **quiero** asignar y retirar supervisores de un equipo **para** que cada supervisor vea y atienda solo a la gente que coordina.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 3 | RF-10 | CU-19 | RN-06 | PD-04 |

```gherkin
Característica: Supervisores del equipo

  Escenario: El alcance cambia de inmediato
    Cuando Andrés asigna a Julián como supervisor de "Retención"
    Entonces ve "Supervisor asignado"
    Y Julián ve la cola de ayuda de "Retención" sin volver a iniciar sesión

  Escenario: Solo usuarios con rol supervisor
    Cuando Andrés intenta asignar a Daniela, que es agente
    Entonces el sistema responde 404 y no la asigna
```

---

## 5. E3. Comunicados

### HU-10. Publicar un comunicado

> **Como** supervisor, **quiero** publicar un comunicado informativo o crítico para una campaña, un equipo o agentes concretos **para** que los cambios de proceso lleguen a todos por un solo canal.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 8 | RF-11 · RNF-07 | CU-07 | RN-08, RN-09, RN-10, RN-11 | PC-02, PC-06, PC-11 |

```gherkin
Característica: Publicación de comunicados

  Escenario: Publicar un comunicado informativo
    Cuando Laura escribe un título de hasta 200 caracteres y un cuerpo de hasta 5000
    Y elige el equipo "Retención" y la prioridad "Informativo"
    Y pulsa "Publicar"
    Entonces ve "Comunicado publicado"
    Y la audiencia queda guardada con los agentes activos de "Retención" en ese momento

  Escenario: Un comunicado crítico exige intervalo de recordatorio
    Cuando Laura elige "Crítico" sin indicar cada cuántos minutos recordar
    Entonces el sistema rechaza el comunicado con 400

  Escenario: Sin destinos o sin audiencia
    Cuando Laura no elige ningún destino
    Entonces ve "Elige al menos un destino"
    Cuando los destinos no alcanzan a ningún agente activo
    Entonces ve "El comunicado no alcanza a ningún agente activo"

  Escenario: El contenido publicado no se puede cambiar
    Dado un comunicado ya publicado
    Cuando alguien intenta modificar su título o su cuerpo en la base de datos
    Entonces PostgreSQL lo impide con "restrict_violation"
```

### HU-11. Publicar solo dentro de mi alcance

> **Como** responsable de la operación, **quiero** que un supervisor solo pueda publicar a sus propios equipos **para** que no se mezclen instrucciones entre campañas de clientes distintos.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 3 | RF-12 · RNF-04 | CU-07 | RN-07 | PC-02, PC-04, PD-06 |

```gherkin
Característica: Alcance del supervisor

  Escenario: Publicar a un equipo ajeno
    Dado que Laura supervisa "Retención" y no supervisa "Tarjetas"
    Cuando intenta publicar un comunicado para el equipo "Tarjetas"
    Entonces el sistema responde 403 "Solo puedes publicar a tus equipos, tus campañas o tus agentes"
    Y no se crea ningún comunicado

  Escenario: Una campaña alcanza solo a sus equipos
    Cuando un supervisor de "Banco del Valle" publica para esa campaña
    Entonces lo reciben los agentes de "Tarjetas"
    Y no lo reciben los agentes de "Telecomunicaciones Andina"

  Escenario: Los selectores solo ofrecen lo permitido
    Cuando Laura abre "Nuevo comunicado"
    Entonces solo puede elegir sus campañas, sus equipos y sus agentes
```

### HU-12. Recibir comunicados al instante

> **Como** agente, **quiero** ver los comunicados nuevos sin recargar la página **para** aplicar el proceso correcto con el siguiente cliente.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 5 | RF-13 · RNF-10, RNF-11, RNF-13 | CU-03 | RN-11 | PG-01, PG-02, PG-03, PC-07, PC-08 |

```gherkin
Característica: Entrega en tiempo real

  Escenario: Llega sin recargar
    Dado que Daniela tiene abierta la página de comunicados
    Cuando Laura publica un comunicado para "Retención"
    Entonces Daniela lo ve aparecer al instante

  Escenario: Llega aunque esté conectada a otra réplica
    Dado que la API y Daniela están conectadas a réplicas distintas del gateway
    Cuando se publica el comunicado
    Entonces Daniela lo recibe igual

  Escenario: No llega a otros equipos
    Cuando Laura publica para "Retención"
    Entonces los agentes de "Tarjetas" no reciben ningún evento

  Escenario: Se pierde la conexión
    Dado que la conexión de Daniela se corta
    Entonces ve "Reconectando…"
    Y al reconectar la bandeja se recarga con los comunicados que llegaron mientras tanto
```

### HU-13. Confirmar que leí un comunicado

> **Como** agente, **quiero** marcar «Leí y entendí» **para** dejar constancia de que conozco el cambio y que dejen de recordármelo.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 3 | RF-14 · RNF-07 | CU-04 | RN-12 | PC-03, PC-05, PC-09, PC-10 |

```gherkin
Característica: Confirmación de lectura

  Escenario: Confirmar dos veces conserva la fecha original
    Dado que Santiago confirmó a las 08:00
    Cuando vuelve a confirmar a las 08:05
    Entonces la fecha de confirmación sigue siendo las 08:00

  Escenario: No se puede confirmar un comunicado ajeno
    Cuando un agente de "Tarjetas" intenta confirmar un comunicado de "Retención"
    Entonces ve "Comunicado no encontrado"

  Escenario: La confirmación es una prueba de auditoría
    Cuando alguien intenta editar o borrar una confirmación en la base de datos
    Entonces el rol de la aplicación recibe "permission denied"
    Y aun el dueño de las tablas recibe "restrict_violation"
```

### HU-14. Seguir quién confirmó

> **Como** supervisor, **quiero** ver en vivo el porcentaje de confirmación, quién confirmó y quién falta **para** hablar solo con quien no se ha enterado.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 3 | RF-15 | CU-08 | — | PC-01 |

```gherkin
Característica: Estado de confirmación

  Antecedentes:
    Dado que Laura publicó un comunicado para Santiago y Daniela

  Escenario: El porcentaje sube cuando un agente confirma
    Entonces el estado muestra 0 % de confirmación
    Cuando Santiago pulsa "Leí y entendí"
    Entonces el estado muestra 50 %, con Santiago en confirmados y Daniela en pendientes

  Escenario: Otro supervisor solo ve a sus agentes
    Dado que el comunicado también llegó a agentes de "Soporte técnico"
    Cuando Julián consulta el estado
    Entonces solo ve a los agentes de sus equipos
    Y el porcentaje se calcula sobre ellos
```

### HU-15. Recordatorios de comunicados críticos

> **Como** supervisor, **quiero** que el sistema insista a quien no ha confirmado un comunicado crítico **para** no tener que perseguir a cada agente.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 8 | RF-16 · RNF-12 | CU-13 | RN-09, RN-13 | PW-01, PW-02, PW-03, PW-04, PW-05 |

```gherkin
Característica: Comunicados críticos con confirmación

  Antecedentes:
    Dado que Laura Gómez supervisa el equipo "Retención"
    Y que Santiago Ramírez y Daniela Ospina son agentes activos de "Retención"
    Y que Laura publicó un comunicado crítico con recordatorio cada 1 minuto

  Escenario: Solo recibe recordatorio quien no ha confirmado
    Dado que Santiago confirmó y Daniela no
    Cuando pasa 1 minuto
    Entonces Daniela recibe "Recordatorio: confirma «…»"
    Y Santiago no recibe ningún recordatorio

  Escenario: Los recordatorios se detienen
    Cuando todos confirman
    O se alcanzan 5 rondas
    O el comunicado vence
    Entonces no se envían más recordatorios

  Escenario: Un trabajo repetido no notifica dos veces
    Cuando la misma ronda se procesa dos veces
    Entonces la segunda ejecución no envía nada

  Escenario: Un reinicio de Redis no pierde recordatorios
    Dado que Redis se reinició y perdió la cola
    Cuando pasa menos de 1 minuto
    Entonces el reconciliador vuelve a programar la ronda desde PostgreSQL
```

---

## 6. E4. Cola de ayuda

### HU-16. Levantar la mano

> **Como** agente, **quiero** pedir ayuda indicando el tipo y un resumen **para** que un supervisor me atienda sin que tenga que levantarme del puesto.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 5 | RF-17, RF-18 · RNF-03 | CU-05 | RN-14, RN-15 | PH-04, PH-05, PH-08, PH-09, PH-10 |

```gherkin
Característica: Solicitud de ayuda

  Escenario: La prioridad la decide el servidor
    Cuando Daniela levanta la mano con el tipo "Cliente difícil" y envía prioridad 1
    Entonces la solicitud queda con prioridad 3
    Y aparece en la cola de los supervisores de "Retención"

  Escenario: Prioridad por tipo
    Entonces "Cliente difícil" tiene prioridad 3, "Aprobación" 2 y "Duda de proceso" 1

  Escenario: Un agente no puede tener dos solicitudes activas
    Dado que Daniela tiene una solicitud "En atención"
    Cuando intenta levantar la mano otra vez
    Entonces el sistema responde "Ya tienes una solicitud activa"

  Escenario: Límite de solicitudes
    Cuando Daniela envía más de 10 solicitudes en un minuto
    Entonces ve "Demasiados intentos. Espera un minuto."

  Escenario: Un resumen malicioso se guarda como texto
    Cuando el resumen contiene "'; DROP TABLE help_requests; --"
    Entonces se guarda tal cual y la tabla sigue intacta
```

### HU-17. Ver la cola de ayuda ordenada

> **Como** supervisor, **quiero** ver las solicitudes de mis equipos ordenadas por prioridad y antigüedad **para** atender primero lo más urgente.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 5 | RF-19, RF-23 | CU-10 | RN-16, RN-19 | PH-03, PH-06 |

```gherkin
Característica: Cola de ayuda

  Escenario: Lo urgente primero
    Dado una "Duda de proceso" creada a las 09:00
    Y un "Cliente difícil" creado a las 09:05
    Cuando Laura abre la cola
    Entonces ve primero el "Cliente difícil"

  Escenario: Solo mis equipos
    Dado una solicitud de un agente de "Tarjetas"
    Entonces no aparece en la cola de Laura

  Escenario: Historial reciente
    Entonces la sección "Resueltas (24 h)" solo muestra las resueltas de las últimas 24 horas
```

### HU-18. Tomar una solicitud sin duplicar la atención

> **Como** supervisor, **quiero** tomar una solicitud de la cola **para** que el agente sepa quién lo va a ayudar y ningún otro supervisor la atienda a la vez.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 5 | RF-20 · RNF-09 | CU-11 | RN-17 | PH-01, PH-06 |

```gherkin
Característica: Cola de ayuda con un único responsable

  Escenario: Dos supervisores toman la misma solicitud al mismo tiempo
    Dado que hay una solicitud pendiente de Daniela
    Cuando Laura y otro supervisor de "Retención" pulsan "Tomar" al mismo tiempo
    Entonces solo uno de ellos queda como responsable
    Y el otro recibe "Otro supervisor ya tomó esta solicitud"

  Escenario: Un supervisor de otro equipo no puede tomarla
    Cuando Paola intenta tomar la solicitud de Daniela
    Entonces el sistema responde 404
```

### HU-19. Resolver una solicitud y medir tiempos

> **Como** supervisor, **quiero** cerrar la solicitud cuando termino **para** liberar al agente y dejar registrados los tiempos de espera y de atención.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Must | 2 | RF-21 | CU-12 | RN-18 | PH-02, PH-07 |

```gherkin
Característica: Resolución de solicitudes

  Escenario: Resolver y medir
    Dado que Laura tomó la solicitud de Daniela 2 minutos después de crearse
    Cuando la resuelve 5 minutos después
    Entonces la solicitud queda "Resuelta"
    Y registra 120 segundos de espera y 300 de atención

  Escenario: Solo quien la tomó puede resolverla
    Cuando otro supervisor intenta resolver la solicitud que tomó Laura
    Entonces el sistema responde 409
```

### HU-20. Seguir el estado de mi solicitud

> **Como** agente, **quiero** ver en vivo si mi solicitud está pendiente, quién la tomó y cuándo se resolvió **para** saber si sigo esperando o ya me van a ayudar.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Should | 3 | RF-22, RF-23 | CU-06 | RN-19 | PG-03, PH-02 |

```gherkin
Característica: Seguimiento de la solicitud

  Escenario: Me avisan cuando la toman y cuando la resuelven
    Dado que Daniela tiene una solicitud pendiente y ve su tiempo de espera
    Cuando Laura la toma
    Entonces Daniela ve "En atención" con el nombre de Laura, sin recargar
    Cuando Laura la resuelve
    Entonces Daniela ve "Tu solicitud quedó resuelta"

  Escenario: Historial de las últimas 24 horas
    Entonces Daniela ve en "Resueltas recientes" solo las de las últimas 24 horas
```

### HU-21. Conversar mientras me atienden

> **Como** agente o supervisor, **quiero** intercambiar mensajes dentro de la solicitud **para** resolver la duda sin cambiar de herramienta ni levantarme del puesto.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Should | 5 | RF-26 | CU-20 | RN-21 | PH-11 |

```gherkin
Característica: Conversación de la solicitud

  Escenario: El agente y el supervisor conversan mientras se atiende
    Dado que Laura tomó la solicitud de Daniela
    Cuando Laura escribe "¿Qué descuento pide el cliente?"
    Entonces Daniela ve el mensaje sin recargar la página
    Y puede responder en la misma conversación

  Escenario: Al resolver, la conversación queda como historial
    Cuando Laura resuelve la solicitud
    Entonces la conversación queda como historial
    Y un nuevo mensaje recibe "Solo puedes escribir mientras un supervisor atiende tu solicitud"

  Escenario: Nadie más puede escribir
    Cuando otro supervisor intenta responder la solicitud de Daniela
    Entonces recibe "Solo quien atiende la solicitud puede responderla"
```

---

## 7. E5. Supervisión e interfaz

### HU-22. Ver quién de mi equipo está conectado

> **Como** supervisor, **quiero** ver qué agentes de mis equipos están conectados **para** saber con quién cuento en el turno.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Should | 5 | RF-24 | CU-09 | RN-20 | PD-07, PG-04, PG-05, PW-06 |

```gherkin
Característica: Presencia

  Escenario: Conectar y desconectar
    Cuando Santiago abre Alza
    Entonces Laura lo ve en "Agentes conectados"
    Cuando Santiago cierra la página
    Entonces Laura lo ve en "Desconectados"

  Escenario: Varias pestañas
    Dado que Santiago tiene Alza abierto en dos pestañas
    Cuando cierra una
    Entonces sigue apareciendo como conectado

  Escenario: Conexión perdida sin aviso
    Cuando Santiago deja de enviar señales de vida durante más de 45 segundos
    Entonces pasa a desconectado
```

### HU-23. Buscar escribiendo en los selectores

> **Como** usuario, **quiero** escribir para filtrar campañas, equipos, supervisores y destinatarios **para** elegir rápido aunque haya cientos de opciones.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Should | 3 | RF-25 · RNF-15, RNF-16 | CU-07, CU-15, CU-18 | — | Verificación manual (14) |

```gherkin
Característica: Selectores con buscador

  Escenario: Filtrar sin tildes
    Cuando Laura escribe "retencion" en el selector de destinos
    Entonces aparece el equipo "Retención"

  Escenario: Uso con teclado
    Cuando Laura navega el selector con las flechas y pulsa Enter
    Entonces se elige la opción resaltada

  Escenario: Valor que no está en la lista
    Cuando escribe un texto que no coincide con ninguna opción
    Entonces ve "Elige una opción de la lista"
```

### HU-24. Interfaz cómoda para turnos largos

> **Como** usuario, **quiero** una interfaz con tema claro y oscuro, accesible y que funcione en el celular **para** trabajar varias horas sin cansar la vista y desde cualquier dispositivo.

| Prioridad | Puntos | Requisitos | Caso de uso | Reglas | Pruebas |
|---|---:|---|---|---|---|
| Should | 5 | RNF-14, RNF-16, RNF-17 | — | — | Verificación manual (14) |

```gherkin
Característica: Interfaz

  Escenario: Cambiar de tema
    Cuando Daniela pulsa "Cambiar a tema oscuro"
    Entonces toda la interfaz pasa a tema oscuro con contraste WCAG AA (≥ 4,5:1)

  Escenario: Pantalla pequeña
    Cuando la ventana mide menos de 760 px de ancho
    Entonces la barra superior pasa a dos filas y el contenido a una columna

  Escenario: Reducir movimiento
    Dado que el sistema operativo tiene activado "reducir movimiento"
    Entonces las animaciones se desactivan

  Escenario: Estados sin depender del color
    Entonces cada estado ("Pendiente", "En atención", "Resuelta") se indica con texto además del color
```

---

## 8. Cobertura

Las 24 historias cubren los **26 requisitos funcionales**: cada RF aparece en al menos una historia. RF-23 (historial reciente) está en HU-17 y en HU-20 porque lo usan el supervisor y el agente. HU-24 no tiene RF: agrupa los requisitos no funcionales de usabilidad que el usuario percibe directamente.

El caso de uso CU-14 (resumen diario) no tiene historia porque es una función de soporte sin usuario que la pida: el worker escribe el resumen en los logs a las 23:00.
