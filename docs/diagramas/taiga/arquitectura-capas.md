# Diagrama de arquitectura por capas

**Cuatro capas: presentación, borde, aplicación y datos**

## Capas

| Capa | Componentes | Responsabilidad |
|---|---|---|
| 1 · Presentación | Vistas por rol (Login, Agente, Supervisor, Admin), componentes (Shell, HelpReplies, SearchSelect, Toasts), `api.js`, `useSocket.js` | Interfaz en React 19 + Vite; token en `sessionStorage`; eventos en vivo |
| 2 · Borde | Nginx | Sirve la SPA, enruta `/api` → api y `/socket.io` → gateway desde un solo origen, añade CSP y cabeceras de seguridad |
| 3 · Aplicación | `api` (Express), `gateway` (Socket.IO), `worker` (BullMQ) y `@floorhub/shared` | Reglas de negocio, entrega de eventos por salas y trabajos en segundo plano |
| 4 · Datos | PostgreSQL 17 y Redis 8 | Fuente de verdad con triggers y permisos mínimos; caché, rate limiting, presencia, colas y pub/sub |

## Flujo

| # | Desde | Hacia | Qué viaja |
|---|---|---|---|
| 1 | Presentación | Borde | Petición HTTPS REST a `/api` |
| 2 | Borde | Aplicación (api) | Proxy de la petición |
| 3 | api | PostgreSQL | SQL parametrizado |
| 4 | api | Redis | Evento publicado (pub/sub) |
| 5 | gateway | Borde → Presentación | Evento en vivo por WebSocket a las salas autorizadas |

## Diagrama

![Diagrama de arquitectura por capas](https://raw.githubusercontent.com/ErickBits/FloorHubisores-atienden-en-tiempo-real./main/docs/diagramas/arquitectura-capas.png)
