# Diagrama de secuencia: conversar sobre una solicitud

**Chat en tiempo real entre el agente y el supervisor que tomó la solicitud**

Participantes: **Agente**, **Supervisor que la tomó**, **api**, **PostgreSQL** y **gateway**.

## Mensajes

| # | Desde | Hacia | Mensaje |
|---|---|---|---|
| — | — | — | 🔁 Se repite mientras la solicitud está «En atención» |
| 1 | Supervisor | api | POST /help-requests/{id}/replies { body } |
| 2 | api | PostgreSQL | INSERT INTO help_request_replies … SELECT … WHERE status = 'in_progress' AND claimed_by = supervisor |
| 3 | PostgreSQL | api | 1 fila |
| 4 | api | Supervisor | 201 { request con la conversación } |
| 5 | api | gateway | emit help:replied → team:{id}:supervisors y user:{agente} |
| 6 | gateway | Agente | Mensaje nuevo en vivo |
| 7 | Agente | api | POST /help-requests/{id}/replies { body } |
| 8 | api | PostgreSQL | INSERT … WHERE status = 'in_progress' AND agent_id = agente |
| 9 | PostgreSQL | api | 1 fila |
| 10 | api | Agente | 201 { request } |
| 11 | api | gateway | emit help:replied |
| 12 | gateway | Supervisor | Respuesta en vivo |
| 13 | Supervisor | api | POST /help-requests/{id}/resolve |
| 14 | api | PostgreSQL | UPDATE … SET status = 'resolved', resolved_at = now() |
| 15 | api | gateway | emit help:resolved |
| 16 | gateway | Agente | «Resuelta»: el chat se cierra |
| 17 | Agente | api | POST /help-requests/{id}/replies (después de resolver) |
| 18 | api | PostgreSQL | INSERT … 0 filas |
| 19 | api | Agente | ❌ 409 cannot_reply |

## Diagrama

![Secuencia de la conversación entre agente y supervisor](https://raw.githubusercontent.com/ErickBits/FloorHubisores-atienden-en-tiempo-real./main/docs/diagramas/sec_conversar.png)
