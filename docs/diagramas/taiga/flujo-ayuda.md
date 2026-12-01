# Diagrama de flujo: solicitudes de ayuda

**Levantar la mano, tomar, conversar y resolver**

Actores (carriles): **Agente**, **Sistema Alza** y **Supervisor**.

## Pasos

| # | Actor | Paso | Siguiente |
|---|---|---|---|
| 1 | Agente | **Inicio** | 2 |
| 2 | Agente | Elige el tipo y escribe un resumen | 3 |
| 3 | Agente | Pulsa «Solicitar ayuda» | 4 |
| 4 | Sistema | **¿Ya tiene una solicitud activa?** | Sí → 5 · No → 6 |
| 5 | Sistema | ❌ Rechaza: solo se permite una solicitud activa | Fin |
| 6 | Sistema | Asigna la prioridad según el tipo: cliente difícil 3 · aprobación 2 · duda de proceso 1 | 7 |
| 7 | Sistema | 🗄️ Guarda la solicitud como «Pendiente» | 8 |
| 8 | Sistema | Avisa en vivo a los supervisores del equipo | 9 |
| 9 | Supervisor | Ve la solicitud en la cola, ordenada por prioridad | 10 |
| 10 | Supervisor | Pulsa «Tomar» | 11 |
| 11 | Sistema | **¿Otro supervisor la tomó primero?** | Sí → 12 · No → 13 |
| 12 | Supervisor | ❌ Ve el aviso «ya fue tomada» (409) | Sigue con la cola → 9 |
| 13 | Sistema | Cambia a «En atención» y mide el tiempo de espera | 14 y 15 |
| 14 | Agente | Ve quién lo atiende y se abre el chat | 16 |
| 15 | Supervisor | Se abre el chat con el agente | 17 |
| 16 | Agente | Escribe un mensaje o responde | 18 |
| 17 | Supervisor | Escribe un mensaje o responde | 18 |
| 18 | Sistema | 🗄️ Guarda el mensaje solo si está «En atención» y lo escribe el agente o quien la tomó | 19 |
| 19 | Sistema | Entrega el mensaje en vivo a la otra parte (`help:replied`) | 16 (agente) y 20 (supervisor) |
| 20 | Supervisor | **¿La consulta quedó resuelta?** | No → 17 · Sí → 21 |
| 21 | Supervisor | Pulsa «Resolver» | 22 |
| 22 | Sistema | Cambia a «Resuelta», cierra el chat y mide el tiempo de atención | 23 |
| 23 | Agente | Ve su solicitud resuelta con los tiempos | Fin |

## Diagrama

![Diagrama de flujo: solicitudes de ayuda](https://raw.githubusercontent.com/ErickBits/FloorHubisores-atienden-en-tiempo-real./main/docs/diagramas/flujo-ayuda.png)
