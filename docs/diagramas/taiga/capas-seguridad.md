# Diagrama de capas de seguridad

**Defensa en profundidad: si una capa falla, la siguiente sigue protegiendo**

## Capas

| Capa | Controles | Dónde está |
|---|---|---|
| 1 · Red e infraestructura | VPC con subredes privadas; RDS sin acceso público; TLS con Caddy; contenedores sin root y de solo lectura; secretos en Kubernetes; CI con OIDC | `deploy/terraform`, `deploy/k8s` |
| 2 · Borde | Un solo origen (sin CORS abierto); CSP, X-Frame-Options DENY, nosniff, Referrer-Policy; cuerpo máximo de 64 kB | `deploy/docker/nginx.conf` |
| 3 · Identidad | bcrypt (10 rondas) con hash ficticio; JWT HS256 de 8 h; 10 inicios de sesión por minuto; sesión por ventana | `services/auth.js`, `shared/scope.js`, `middleware/rateLimit.js` |
| 4 · Autorización | `requireRole` en cada ruta; alcance por equipo o campaña; usuario activo verificado en cada petición y en el socket; salas por usuario y equipo; zod | `middleware/auth.js`, `validation.js`, `gateway/server.js` |
| 5 · Datos | Consultas parametrizadas; rol con privilegio mínimo; triggers de inmutabilidad; RDS cifrada | `db/migrations` |

El detalle y el estado real de cada control están en el documento 05 (Políticas de seguridad).

## Diagrama

![Diagrama de capas de seguridad](https://raw.githubusercontent.com/ErickBits/FloorHubisores-atienden-en-tiempo-real./main/docs/diagramas/capas-seguridad.png)
