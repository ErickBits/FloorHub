# Manual de Usuario — Supervisor — Alza

*Comunicados y ayuda en vivo para el piso de operaciones*

Esta guía cubre solo el rol de **supervisor**: atiende la cola de ayuda, conversa con tus agentes, publica comunicados y sigue su confirmación. Hay un manual por rol: [agente](13-manual-de-usuario-agente.md), [supervisor](13-manual-de-usuario-supervisor.md), [administrador](13-manual-de-usuario-administrador.md).

La versión maquetada para imprimir está en [manual/manual-de-usuario-supervisor.pdf](manual/manual-de-usuario-supervisor.pdf) y la editable en [ODT](manual/manual-de-usuario-supervisor.odt).

## Tabla de contenido

1. [Antes de empezar](#1-antes-de-empezar)
2. [Acceso al sistema](#2-acceso-al-sistema)
3. [Recorrido por la interfaz](#3-recorrido-por-la-interfaz)
4. [Guía del supervisor](#4-guía-del-supervisor)
5. [Preguntas frecuentes y solución de problemas](#5-preguntas-frecuentes-y-solución-de-problemas)

---

## 1. Antes de empezar

### Qué necesitas

| Elemento | Requisito |
|---|---|
| Navegador | Google Chrome, Microsoft Edge, Mozilla Firefox o Safari en una versión actual |
| Conexión | Acceso a la red donde está publicada Alza; la conexión en vivo usa WebSocket |
| Pantalla | Computador, tableta o celular; se recomienda 1280 × 720 o más |
| Cuenta | Un usuario creado por el administrador (no hay registro abierto) |

### Tipos de usuario

| Rol | Quién es | Qué hace en Alza |
|---|---|---|
| Agente | Persona que atiende llamadas o chats de clientes | Lee y confirma comunicados, pide ayuda y conversa con el supervisor que lo atiende |
| Supervisor | Líder de uno o varios equipos | Atiende la cola de ayuda, publica comunicados y ve la presencia de su equipo |
| Administrador | Responsable de la plataforma | Crea y edita usuarios, campañas y equipos, y asigna supervisores |

Una **campaña** agrupa los equipos que atienden a un mismo cliente. Un agente pertenece a un solo equipo; un supervisor puede supervisar varios.

### Conceptos básicos

| Tipo de comunicado | Uso | Recordatorios |
|---|---|---|
| Informativo | Avisos generales: mantenimientos, horarios, noticias | No |
| Crítico | Cambios que el agente debe aplicar ya: precios, guiones, procesos | Cada N minutos a quien no ha confirmado, hasta 5 rondas |

| Tipo de solicitud de ayuda | Prioridad | Ejemplo |
|---|---|---|
| Cliente difícil | 3 · Alta (borde rojo) | El cliente exige hablar con un superior |
| Aprobación | 2 · Media (borde ámbar) | Autorizar un descuento mayor al permitido |
| Duda de proceso | 1 · Baja (borde terracota) | ¿Se puede ofrecer este plan a un cliente con mora? |

| Estado de una solicitud | Significado |
|---|---|
| Pendiente | En la cola, esperando a que un supervisor la tome |
| En atención | Un supervisor la tomó; se abre la conversación y se mide el tiempo de espera |
| Resuelta | El supervisor la cerró; la conversación queda como historial y se mide el tiempo de atención |

### Cuentas de prueba

En una instalación local, todas usan la contraseña `Demo-FloorHub-2026`.

| Rol | Nombre | Correo | Equipo |
|---|---|---|---|
| Supervisor | Laura Valentina Gómez | `laura.gomez@floorhub.com` | Retención |
| Supervisor | Julián Andrés Herrera | `julian.herrera@floorhub.com` | Soporte técnico |
| Supervisor | Paola Andrea Castaño | `paola.castano@floorhub.com` | Tarjetas |

## 2. Acceso al sistema

### 2.1. Iniciar sesión

1. Abre Alza en el navegador: <https://www.AlzaHubBPO.com>.
2. Escribe tu correo y tu contraseña.
3. Pulsa **Entrar**. El sistema abre los módulos de tu rol.

![Pantalla de inicio de sesión](manual/capturas/01-inicio-de-sesion.png)

> Tras 10 intentos fallidos en un minuto, el acceso se bloquea temporalmente. La sesión dura un turno (8 horas); al vencer, el sistema vuelve a pedir tus datos.

Cada ventana o pestaña conserva su propia sesión, así que puedes abrir varias con usuarios distintos en el mismo navegador.

### 2.2. Tema claro u oscuro

Pulsa el botón con el **sol** o la **luna** (en la barra superior, o arriba a la derecha en el inicio de sesión) para cambiar entre el tema claro y el oscuro. El navegador recuerda tu elección; la primera vez se usa el tema de tu sistema operativo. Ambos temas tienen el mismo contenido y colores con buen contraste.

![Inicio de sesión en tema oscuro](manual/capturas/02-inicio-de-sesion-oscuro.png)

### 2.3. Cerrar sesión

Pulsa el botón **Salir** (flecha, en el extremo derecho de la barra superior). El token de la ventana se borra de inmediato.

## 3. Recorrido por la interfaz

Todas las pantallas tienen la misma estructura de tres zonas:

| Zona | Qué contiene |
|---|---|
| Barra superior | Logo, los **módulos** de tu rol (con contadores en vivo), indicador de conexión, botón de tema, tu nombre y rol, y **Salir** |
| Franja de la página | Si el módulo tiene varias páginas, un selector de **subpáginas**; luego el título, una descripción y los **indicadores**: tarjetas con los números clave de la página |
| Contenido | Tarjetas con la información y los formularios; en pantallas anchas se reparten en dos columnas |

- **Indicador de conexión:** «● Disponible» significa que estás conectado y recibes los cambios al instante; «Reconectando…» indica que se perdió la conexión. Al recuperarse, la página se actualiza sola.
- **Avisos emergentes:** aparecen en la esquina inferior derecha (nuevo comunicado, recordatorio, mensaje nuevo, errores) y se cierran solos.
- **Buscadores:** no distinguen tildes («munoz» encuentra «Muñoz»). En los selectores puedes usar ↑ ↓ para moverte, Enter para elegir y Esc para cerrar.
- **En el celular:** la barra superior pasa a dos filas (logo y botones arriba, módulos debajo) y el contenido se muestra en una sola columna.

## 4. Guía del supervisor

Tienes dos módulos en la barra superior: **Piso** (subpáginas *Cola de ayuda* y *Presencia*) y **Comunicados** (subpáginas *Nuevo comunicado* y *Comunicados publicados*).

### 4.1. Atender la cola de ayuda

En **Piso › Cola de ayuda**, los indicadores muestran las solicitudes en espera, en atención, resueltas en 24 horas y los agentes conectados. La tarjeta **Solicitudes abiertas** las ordena por prioridad y luego por antigüedad; el borde izquierdo indica la prioridad: rojo alta, ámbar media e índigo baja.

1. Pulsa **Tomar** en la solicitud que vas a atender. El agente ve tu nombre al instante.
2. Lee la consulta del agente, que aparece destacada en la tarjeta.
3. Escribe en **Mensaje para el agente** y pulsa **Enviar mensaje**. El agente lo ve al instante y puede contestarte; la conversación sigue abierta hasta que resuelvas.
4. Pulsa **Resolver**. Quedan registrados los tiempos de espera y de atención, y la solicitud pasa a **Resueltas (24 h)**, en la columna derecha.

![Cola de ayuda: una solicitud pendiente y otra en atención con su conversación](manual/capturas/20-supervisor-cola.png)

> Si otro supervisor tomó la solicitud un instante antes, verás un aviso. Cada solicitud tiene un único responsable, y solo ese supervisor puede conversar con el agente mientras está en atención.

### 4.2. Ver la presencia

En **Piso › Presencia** cada agente de tus equipos aparece en una ficha con sus iniciales y su estado: punto verde y borde verde si está conectado. Puedes buscar por nombre y marcar **Solo conectados**.

![Presencia del equipo](manual/capturas/21-supervisor-presencia.png)

### 4.3. Publicar un comunicado

1. Entra a **Comunicados › Nuevo comunicado**.
2. Escribe el título y el mensaje. A la derecha, la **Vista previa** muestra cómo lo verá el agente.
3. En **Dirigido a**, busca la campaña, el equipo o el agente y elígelo.
4. Elige la prioridad. Si es **Crítico**, indica cada cuántos minutos recordar (de 1 a 240).
5. Pulsa **Publicar comunicado**.

![Nuevo comunicado con vista previa](manual/capturas/22-supervisor-nuevo-comunicado.png)

> Solo puedes publicar a tus equipos, a agentes de esos equipos o a campañas donde supervises al menos un equipo. Un comunicado publicado no se puede editar: para corregirlo, publica uno nuevo.

### 4.4. Seguir la confirmación

En **Comunicados › Comunicados publicados** los indicadores muestran el total publicado, los críticos y la confirmación global. Cada fila tiene una barra con el porcentaje de confirmación. Pulsa un comunicado para ver quién confirmó (con la hora) y quién falta (con los recordatorios recibidos). Se actualiza en vivo.

![Detalle de confirmación de un comunicado](manual/capturas/23-supervisor-comunicados-publicados.png)

### 4.5. Trabajar con el tema oscuro

En turnos nocturnos o salas con poca luz, el tema oscuro reduce el brillo sin perder contraste. Cámbialo con el botón de la luna en la barra superior.

![Cola de ayuda en tema oscuro](manual/capturas/24-supervisor-cola-oscuro.png)

## 5. Preguntas frecuentes y solución de problemas

| Situación | Qué hacer |
|---|---|
| «Correo o contraseña incorrectos» | Revisa mayúsculas y espacios. Si sigue, pide al administrador que restablezca tu contraseña o verifique que tu usuario esté activo. |
| No puedo entrar tras varios intentos | Superaste 10 intentos en un minuto. Espera un minuto. |
| Aparece «Reconectando…» | Se perdió la conexión en vivo. Revisa tu red; al reconectar, la página se actualiza sola. |
| La pantalla se ve muy brillante u oscura | Cambia de tema con el botón del sol o la luna. |
| Aviso al pulsar **Tomar** | Otro supervisor la tomó un instante antes. Sigue con la siguiente de la cola. |
| No puedo escribirle al agente | Solo quien tomó la solicitud conversa con el agente, y solo mientras está «En atención». |
| No encuentro un equipo al publicar | Solo aparecen tus equipos. Pide al administrador que te asigne como supervisor. |
| Quiero corregir un comunicado | Los comunicados publicados no se editan. Publica uno nuevo. |

Los términos del dominio están en el [glosario](15-glosario-tecnico.md).
