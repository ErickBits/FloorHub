# Arquitectura del Frontend y Gestión de Roles de Usuario

## 1. Arquitectura de la interfaz de usuario

El frontend es una **SPA (Single Page Application)** de React construida con Vite. Nginx la sirve como archivos estáticos y, en el mismo origen, hace de proxy hacia la API (`/api`) y el gateway (`/ws`). Por eso el navegador no necesita CORS.

### 1.1. Stack tecnológico

| Necesidad | Tecnología | Versión | Motivo |
|---|---|---|---|
| Interfaz | React | 19 | Componentes y escape automático de contenido (mitiga XSS) |
| Empaquetado | Vite | 8 | Compilación rápida y build estático para Nginx |
| Tiempo real | socket.io-client | 4.8 | Reconexión automática; solo transporte WebSocket |
| Enrutado | Hash (`#/ruta`) propio, en `router.js` | — | No requiere configuración en Nginx y cada ventana conserva su página |
| Estilos | CSS propio con variables (`styles.css`) | — | Tema claro y oscuro con los colores de la marca, sin dependencias |
| Iconos | SVG en línea (`Icon.jsx`) | — | Sin librerías ni peticiones extra |
| Sesión | `sessionStorage` | — | Una sesión independiente por ventana |

### 1.2. Vista previa de la interfaz

| Inicio de sesión | Cola de ayuda (supervisor, tema oscuro) |
|---|---|
| ![Inicio de sesión](manual/capturas/01-inicio-de-sesion.png) | ![Cola de ayuda en tema oscuro](manual/capturas/24-supervisor-cola-oscuro.png) |

## 2. Estructura de directorios del frontend (`apps/web/src/`)

```text
apps/web/src/
├── main.jsx            # Punto de entrada: monta <App />
├── App.jsx             # Restaura la sesión, elige la vista según el rol y muestra los avisos
├── api.js              # fetch a /api con el token; cierra sesión ante un 401
├── useSocket.js        # Conexión a /ws, heartbeat cada 15 s y recarga al reconectar
├── router.js           # useHashRoute, href y navigate
├── format.js           # Fechas, duraciones y etiquetas en español
├── theme.js            # useTheme: alterna el tema claro u oscuro y lo recuerda
├── styles.css          # Tokens de color por tema, componentes, animaciones y diseño adaptable
├── components/
│   ├── Shell.jsx       # Barra superior con módulos, franja de página (PageHeader e indicadores), tema y «Salir»
│   ├── Icon.jsx        # Iconos SVG de trazo
│   ├── HelpReplies.jsx # Conversación de una solicitud y formulario para responder
│   ├── SearchSelect.jsx# Selector con buscador, sin distinción de tildes ni mayúsculas
│   ├── Tick.jsx        # Tiempo transcurrido que avanza solo cada segundo
│   └── Toasts.jsx      # Avisos temporales (6 s)
└── views/
    ├── LoginView.jsx
    ├── AgentView.jsx
    ├── SupervisorView.jsx
    └── AdminView.jsx
```

Fuera de `src/`, `apps/web/public/` guarda `favicon.svg` y `theme-init.js`, que aplica el tema guardado antes del primer pintado (va en un archivo aparte porque la CSP no permite scripts en línea).

**Ciclo de vida de la sesión:**

1. Al iniciar sesión, `LoginView` guarda el token en `sessionStorage` y pide `GET /api/auth/me`.
2. `App.jsx` elige la vista con el mapa `VIEWS = { agent, supervisor, admin }`.
3. Si cualquier petición responde **401**, `api.js` llama al manejador que borra el token y vuelve al inicio de sesión.
4. `useSocket` conecta a `/ws` enviando el token en el *handshake*. En cada evento `connect` (también al reconectar) la vista vuelve a pedir su estado por REST, porque los eventos emitidos durante un corte se pierden.

## 3. Matriz de roles y permisos (RBAC)

El rol se guarda en `users.role` y se verifica **en el servidor** en cada petición (`requireRole`) y al entrar a las salas de WebSocket. Ocultar un botón en la interfaz es solo comodidad, no seguridad.

| Acción | Agente | Supervisor | Administrador |
|---|:---:|:---:|:---:|
| Iniciar y cerrar sesión | ✅ | ✅ | ✅ |
| Ver sus comunicados y confirmar lectura | ✅ | — | — |
| Levantar la mano y seguir su solicitud | ✅ | — | — |
| Conversar sobre una solicitud «En atención» | ✅ (la propia) | ✅ (las que tomó) | — |
| Publicar comunicados (solo a sus equipos y campañas) | — | ✅ | — |
| Ver el porcentaje de confirmación | — | ✅ | — |
| Ver la cola de ayuda de sus equipos, tomar y resolver | — | ✅ | — |
| Ver la presencia de sus agentes | — | ✅ | — |
| Gestionar usuarios, campañas, equipos y supervisores | — | — | ✅ |

### Reglas de visibilidad

| Rol | Comunicados | Solicitudes de ayuda |
|---|---|---|
| Agente | Aquellos en los que es destinatario y no han vencido | Las propias (resueltas, solo las de las últimas 24 h) |
| Supervisor | Los propios y los que alcanzan a agentes de sus equipos | Las de sus equipos |
| Administrador | No participa en la operación diaria | No participa en la operación diaria |

Un supervisor solo ve en el detalle de un comunicado ajeno a los agentes de **sus** equipos; el autor ve a toda la audiencia.

## 4. Mapa de navegación

![Mapa de navegación](diagramas/mapa_navegacion.png)

### 4.1. Vista pública (sin autenticación)

| Página | Ruta | Contenido |
|---|---|---|
| Inicio de sesión | (sin hash) | Correo, contraseña y botón para entrar |

### 4.2. Vistas protegidas por rol

| Rol | Página | Ruta | Contenido |
|---|---|---|---|
| Agente | Comunicados | `#/comunicados` | Bandeja con los comunicados sin confirmar primero y luego los más recientes, botón «Leí y entendí» y aviso de recordatorio |
| Agente | Levantar la mano | `#/ayuda` | Formulario (tipo y resumen), estado de la solicitud activa con su conversación y, al lado, «Resueltas recientemente» (o una guía de 3 pasos si aún no hay) |
| Supervisor | Cola de ayuda | `#/cola` | Solicitudes abiertas por prioridad y antigüedad con espera en vivo, «Tomar», conversación, «Resolver» y, al lado, «Resueltas (24 h)» |
| Supervisor | Presencia | `#/presencia` | Fichas de los agentes de sus equipos con iniciales y estado conectado o desconectado |
| Supervisor | Nuevo comunicado | `#/comunicados/nuevo` | Título, cuerpo, prioridad, intervalo de recordatorio y destinos con buscador; al lado, vista previa en vivo de cómo lo verá el agente |
| Supervisor | Comunicados publicados | `#/comunicados` | Lista con porcentaje; al desplegar uno, confirmados y pendientes con su número de recordatorios |
| Administrador | Usuarios | `#/usuarios`, `#/usuarios/nuevo`, `#/usuarios/{id}` | Listado con filtro por rol y búsqueda; alta y edición |
| Administrador | Campañas | `#/campanas`, `#/campanas/nueva`, `#/campanas/{id}` | Listado, alta y edición |
| Administrador | Equipos | `#/equipos`, `#/equipos/nuevo`, `#/equipos/{id}` | Listado, alta y edición con asignación de supervisores y lista de agentes |

Si la ruta no existe para el rol, la vista abre su página por defecto (`comunicados`, `cola` o `usuarios`).

## 5. Estructura de la pantalla e indicadores en vivo

Como cada rol tiene pocas funciones, no hay menú lateral: los módulos van en la **barra superior** y el espacio se usa para el contenido.

| Zona | Contenido |
|---|---|
| Barra superior (fija) | Logo, un **módulo** por pestaña con su contador, estado de conexión, botón de tema, usuario y «Salir» |
| Franja espresso | Selector de **subpáginas** del módulo (si tiene varias), título, descripción e **indicadores** de la página |
| Contenido | Tarjetas superpuestas a la franja; en pantallas anchas, dos columnas (principal y de apoyo) |

| Rol | Módulos (barra superior) | Subpáginas |
|---|---|---|
| Agente | Comunicados · Levantar la mano | — |
| Supervisor | Piso · Comunicados | Cola de ayuda, Presencia · Nuevo comunicado, Comunicados publicados |
| Administrador | Usuarios · Campañas · Equipos | Listado y Agregar en cada uno |

Los contadores se actualizan con los eventos del socket:

| Rol | Dónde | Contador |
|---|---|---|
| Agente | Módulo Comunicados | Comunicados críticos sin confirmar (rojo) |
| Agente | Módulo Levantar la mano | Estado de la solicitud activa: «Pendiente» o «En atención» |
| Supervisor | Módulo Piso y subpágina Cola de ayuda | Solicitudes pendientes |
| Supervisor | Subpágina Presencia | Conectados sobre el total, por ejemplo `2/3` |

Los **indicadores** de la franja resumen cada página: por ejemplo, en la cola de ayuda muestran solicitudes en espera, en atención, resueltas en 24 h y agentes conectados; en usuarios, el total, los activos, los agentes y los supervisores. Se calculan en el navegador con los datos que la vista ya cargó.

## 6. Sistema de diseño

La [guía de marca](branding/guia-de-marca.pdf) documenta logo, colores, tipografía y componentes. En el código:

- **Tokens de color:** cada color es una variable CSS con un valor para `[data-theme='light']` y otro para `[data-theme='dark']`. La paleta «Brasa» usa una armonía análoga cálida (terracota `#C2410C`, naranja y ámbar) sobre neutros de piedra y una franja espresso. Los estados se separan de la marca por tono y siempre van con texto: carmesí para crítico, ocre-amarillo para atención (nunca naranja, para no confundirse con la marca) y esmeralda para éxito.
- **Contraste:** todos los pares de texto y fondo cumplen WCAG AA (≥ 4,5:1) en ambos temas.
- **Tema:** el botón sol/luna alterna el tema y lo guarda en `localStorage` (`floorhub.theme`); la primera vez se usa el del sistema operativo.
- **Movimiento:** entrada escalonada del contenido, elevación de tarjetas al pasar el cursor y pulso solo en lo que exige acción (críticos sin confirmar y conexión). Todo se desactiva con «reducir movimiento».
- **Tipografía:** Inter si está instalada; si no, Segoe UI o la fuente del sistema (la CSP no permite cargar fuentes externas).

## 7. Accesibilidad y diseño adaptable

- **Selectores con buscador** (`SearchSelect`): se usan con teclado, tienen roles ARIA y filtran sin distinguir tildes («Tecnico» encuentra «Técnico»).
- **Estados con texto además del color:** «Crítico», «Pendiente», «En atención», «Activo» e «Inactivo» se leen aunque no se distinga el color.
- **Foco visible:** anillo terracota en campos, botones y enlaces.
- **Diseño adaptable:** por debajo de 960 px las dos columnas pasan a una; por debajo de 760 px la barra superior pasa a dos filas (logo y acciones arriba, módulos debajo) y los indicadores se ordenan de dos en dos.
- **Textos en español** en toda la interfaz y en los mensajes de error de la API.

## 8. Seguridad en el cliente

| Riesgo | Mitigación |
|---|---|
| XSS que robe el token de `sessionStorage` | React escapa el contenido y Nginx envía una CSP `default-src 'self'` que bloquea scripts externos |
| Clickjacking | `X-Frame-Options: DENY` y `frame-ancestors 'none'` |
| Token vencido o usuario desactivado | La API responde 401 y la SPA cierra la sesión automáticamente |
| Mezcla de sesiones entre usuarios | `sessionStorage` es independiente por ventana |
