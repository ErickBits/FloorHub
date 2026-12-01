# MER · Seguridad y administración

**Usuarios, roles, campañas, equipos y supervisores · 4 tablas**

## Tablas

| Tabla | Para qué sirve |
|---|---|
| campaigns | Cliente o línea de negocio; agrupa equipos |
| teams | Equipo de agentes dentro de una campaña |
| users | Cuentas de agentes, supervisores y administradores |
| team_supervisors | Qué supervisores atienden cada equipo (N:M) |

## Reglas de seguridad y administración

| Regla | Cómo se cumple |
|---|---|
| Roles | Enumeración `user_role`: agent, supervisor, admin |
| Contraseñas | Solo el hash bcrypt; la API nunca devuelve `password_hash` |
| Correo único | Índice único sobre `lower(email)` |
| Coherencia de rol | CHECK: solo el agente tiene `team_id` |
| Alcance del supervisor | Lo definen sus filas en `team_supervisors` |
| Baja lógica | `is_active = false`; no se borran filas |
| Permisos | El rol `floorhub_app` no tiene DELETE ni TRUNCATE |

## Diagrama

![MER · Seguridad y administración](https://raw.githubusercontent.com/ErickBits/FloorHubisores-atienden-en-tiempo-real./main/docs/diagramas/mer-seguridad-administracion.png)
