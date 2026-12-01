# MER · Operación

**Comunicados con confirmación y cola de ayuda con conversación · 6 tablas**

Las tablas grises (`campaigns`, `teams`, `users`) pertenecen al módulo de seguridad y administración; aquí solo se muestra su llave.

## Tablas

| Módulo | Tabla | Para qué sirve |
|---|---|---|
| Comunicados | announcements | Comunicado publicado (inmutable) |
| Comunicados | announcement_targets | A quién se dirigió: campaña, equipo o agente |
| Comunicados | announcement_recipients | Audiencia congelada al publicar y recordatorios |
| Comunicados | announcement_acks | Confirmaciones de lectura (solo inserción) |
| Cola de ayuda | help_requests | Solicitud: tipo, prioridad, estado y tiempos |
| Cola de ayuda | help_request_replies | Mensajes entre el agente y el supervisor |

## Reglas

- Un destino apunta a una sola cosa (CHECK `num_nonnulls = 1`).
- La audiencia se calcula y congela al publicar.
- Las confirmaciones no se pueden editar ni borrar (permisos y triggers).
- Un agente tiene a lo sumo una solicitud activa (índice único parcial).
- Solo se conversa mientras la solicitud está «En atención».

## Diagrama

![MER · Operación](https://raw.githubusercontent.com/ErickBits/FloorHubisores-atienden-en-tiempo-real./main/docs/diagramas/mer-operacion.png)
