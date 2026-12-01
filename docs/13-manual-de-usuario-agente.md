# Manual de Usuario — Agente — Alza

*Comunicados y ayuda en vivo para el piso de operaciones*

Esta guía cubre solo el rol de **agente**: lee y confirma comunicados, pide ayuda y conversa con tu supervisor. Hay un manual por rol: [agente](13-manual-de-usuario-agente.md), [supervisor](13-manual-de-usuario-supervisor.md), [administrador](13-manual-de-usuario-administrador.md).

La versión maquetada para imprimir está en [manual/manual-de-usuario-agente.pdf](manual/manual-de-usuario-agente.pdf) y la editable en [ODT](manual/manual-de-usuario-agente.odt).

## Tabla de contenido

1. [Antes de empezar](#1-antes-de-empezar)
2. [Acceso al sistema](#2-acceso-al-sistema)
3. [Recorrido por la interfaz](#3-recorrido-por-la-interfaz)
4. [Guía del agente](#4-guía-del-agente)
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
| Agente | Santiago Ramírez | `santiago.ramirez@floorhub.com` | Retención |
| Agente | Daniela Ospina | `daniela.ospina@floorhub.com` | Retención |
| Agente | Camilo Rincón | `camilo.rincon@floorhub.com` | Retención |
| Agente | Valentina Muñoz | `valentina.munoz@floorhub.com` | Soporte técnico |
| Agente | Sebastián Cárdenas | `sebastian.cardenas@floorhub.com` | Soporte técnico |
| Agente | Mariana López | `mariana.lopez@floorhub.com` | Soporte técnico |
| Agente | Felipe Arango | `felipe.arango@floorhub.com` | Tarjetas |
| Agente | Natalia Quintero | `natalia.quintero@floorhub.com` | Tarjetas |
| Agente | Juan David Mejía | `juan.mejia@floorhub.com` | Tarjetas |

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

## 4. Guía del agente

Tienes dos módulos en la barra superior: **Comunicados** y **Levantar la mano**.

### 4.1. Leer y confirmar comunicados

En **Comunicados** ves los avisos dirigidos a ti, en tarjetas. Los indicadores de la franja muestran cuántos críticos te faltan por confirmar, el total y los confirmados. Los críticos sin confirmar tienen borde rojo y un brillo suave; el módulo muestra en rojo cuántos te faltan.

1. Lee el comunicado completo.
2. Pulsa **Leí y entendí**.
3. La tarjeta muestra «Confirmado el …» con la fecha y hora, y tu supervisor lo ve al instante.

![Comunicados del agente](manual/capturas/10-agente-comunicados.png)

> Si no confirmas un comunicado crítico recibirás recordatorios, y la tarjeta se resalta. La confirmación no se puede deshacer: queda como registro de auditoría.

### 4.2. Levantar la mano

1. Entra a **Levantar la mano**.
2. En **Nueva solicitud**, elige qué necesitas: cliente difícil, aprobación o duda de proceso.
3. Escribe un resumen corto (hasta 500 caracteres).
4. Pulsa **Solicitar ayuda**.

![Formulario para pedir ayuda y, al lado, las solicitudes resueltas](manual/capturas/12-agente-levantar-la-mano.png)

Mientras esperas, la tarjeta **Tu solicitud** muestra «Pendiente» y el tiempo que llevas esperando. El módulo de la barra superior también muestra el estado.

![Solicitud pendiente con el tiempo de espera](manual/capturas/11-agente-solicitud-pendiente.png)

> Solo puedes tener una solicitud activa a la vez.

### 4.3. Conversar con tu supervisor

Cuando un supervisor toma tu solicitud, la tarjeta cambia a «En atención», muestra su nombre y cuánto esperaste, y se abre la conversación:

1. Lee los mensajes del supervisor: aparecen al instante, a la izquierda.
2. Escribe tu respuesta en **Mensaje para …** (hasta 1000 caracteres).
3. Pulsa **Enviar mensaje**. Tus mensajes aparecen a la derecha, resaltados.

![Conversación con el supervisor mientras la solicitud está en atención](manual/capturas/13-agente-conversacion.png)

Cuando el supervisor la resuelve, la conversación se cierra y la solicitud pasa a **Resueltas recientemente** (columna derecha), con los tiempos de espera y de atención y los mensajes como historial.

### 4.4. Usar Alza en el celular

Todas las funciones están disponibles en el celular. Desliza la fila de módulos si no caben todos.

![Comunicados en un celular](manual/capturas/14-agente-celular.png)

## 5. Preguntas frecuentes y solución de problemas

| Situación | Qué hacer |
|---|---|
| «Correo o contraseña incorrectos» | Revisa mayúsculas y espacios. Si sigue, pide al administrador que restablezca tu contraseña o verifique que tu usuario esté activo. |
| No puedo entrar tras varios intentos | Superaste 10 intentos en un minuto. Espera un minuto. |
| Aparece «Reconectando…» | Se perdió la conexión en vivo. Revisa tu red; al reconectar, la página se actualiza sola. |
| La pantalla se ve muy brillante u oscura | Cambia de tema con el botón del sol o la luna. |
| No puedo pedir ayuda | Ya tienes una solicitud activa. Espera a que se resuelva. |
| No puedo escribir en la conversación | Solo se puede escribir mientras la solicitud está «En atención». Si ya se resolvió, levanta la mano de nuevo. |

Los términos del dominio están en el [glosario](15-glosario-tecnico.md).
