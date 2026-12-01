# Manual de Usuario — Administrador — Alza

*Comunicados y ayuda en vivo para el piso de operaciones*

Esta guía cubre solo el rol de **administrador**: gestiona usuarios, campañas, equipos y la asignación de supervisores. Hay un manual por rol: [agente](13-manual-de-usuario-agente.md), [supervisor](13-manual-de-usuario-supervisor.md), [administrador](13-manual-de-usuario-administrador.md).

La versión maquetada para imprimir está en [manual/manual-de-usuario-administrador.pdf](manual/manual-de-usuario-administrador.pdf) y la editable en [ODT](manual/manual-de-usuario-administrador.odt).

## Tabla de contenido

1. [Antes de empezar](#1-antes-de-empezar)
2. [Acceso al sistema](#2-acceso-al-sistema)
3. [Recorrido por la interfaz](#3-recorrido-por-la-interfaz)
4. [Guía del administrador](#4-guía-del-administrador)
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

### Cuentas de prueba

En una instalación local, todas usan la contraseña `Demo-FloorHub-2026`.

| Rol | Nombre | Correo | Equipo |
|---|---|---|---|
| Administrador | Andrés Felipe Morales | `andres.morales@floorhub.com` | — |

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

## 4. Guía del administrador

Tienes tres módulos en la barra superior: **Usuarios**, **Campañas** y **Equipos**. Cada uno tiene dos subpáginas: el listado y el formulario para agregar. Los indicadores de cada listado muestran sus totales.

### 4.1. Usuarios

El **Listado de usuarios** muestra a todas las personas con sus iniciales, correo, rol, equipo y estado. Usa el buscador (nombre, correo o equipo) y el filtro por rol. Los indicadores muestran el total, los activos, los agentes y los supervisores.

![Listado de usuarios](manual/capturas/30-admin-usuarios.png)

**Agregar un usuario**

1. Entra a **Usuarios › Agregar usuario** (o pulsa el botón blanco **Agregar usuario** de la franja).
2. Escribe el nombre completo, el correo y una contraseña inicial de al menos 8 caracteres.
3. Elige el rol. Si es **Agente**, busca y elige su equipo.
4. Pulsa **Crear usuario**.

![Agregar usuario](manual/capturas/31-admin-agregar-usuario.png)

> Solo los agentes pertenecen directamente a un equipo. Un supervisor se crea sin equipo y luego se asigna desde la página del equipo.

**Editar o desactivar un usuario:** pulsa **Editar** en su fila. Puedes cambiar el nombre, el rol, el equipo y la contraseña (déjala vacía para conservarla). Desmarca **Usuario activo** para impedirle iniciar sesión. Los usuarios no se borran, para conservar el historial.

![Editar usuario](manual/capturas/32-admin-editar-usuario.png)

### 4.2. Campañas

En **Campañas › Listado de campañas** ves cada campaña con su número de equipos y su estado. Con **Agregar campaña** creas una; con **Editar** la renombras o la desactivas.

![Listado de campañas](manual/capturas/33-admin-campanas.png)

### 4.3. Equipos y supervisores

Con **Equipos › Agregar equipo** eliges la campaña y escribes el nombre. Al crearlo se abre su página para asignar supervisores. En la edición puedes renombrarlo, desactivarlo, asignar o quitar supervisores y ver sus agentes.

![Listado de equipos](manual/capturas/34-admin-equipos.png)

![Editar equipo y asignar supervisores](manual/capturas/35-admin-editar-equipo.png)

> Un equipo sin supervisor aparece con «Sin supervisor» en ámbar y suma en el indicador **Sin supervisor**: sus solicitudes de ayuda no tendrían quién las atienda.

### 4.4. Tema oscuro

El botón de la luna en la barra superior cambia todo el sistema al tema oscuro; el del sol lo devuelve al claro.

![Listado de usuarios en tema oscuro](manual/capturas/36-admin-usuarios-oscuro.png)

## 5. Preguntas frecuentes y solución de problemas

| Situación | Qué hacer |
|---|---|
| «Correo o contraseña incorrectos» | Revisa mayúsculas y espacios. Si sigue, pide al administrador que restablezca tu contraseña o verifique que tu usuario esté activo. |
| No puedo entrar tras varios intentos | Superaste 10 intentos en un minuto. Espera un minuto. |
| Aparece «Reconectando…» | Se perdió la conexión en vivo. Revisa tu red; al reconectar, la página se actualiza sola. |
| La pantalla se ve muy brillante u oscura | Cambia de tema con el botón del sol o la luna. |
| Un agente no aparece en el equipo | Edita el usuario y elige el equipo correcto. |
| No puedo asignar a alguien como supervisor | Solo aparecen usuarios activos con rol Supervisor. Revisa su rol en **Editar usuario**. |

Los términos del dominio están en el [glosario](15-glosario-tecnico.md).
