# Documentación de Alza

Documentación técnica y funcional de **Alza**, la plataforma interna para el piso de operaciones de un BPO: comunicados con confirmación de lectura auditable y cola de ayuda con un único responsable.

Todo lo que dice esta documentación sale del código del repositorio (versión del 20/11/2026). Las 50 pruebas automáticas se ejecutaron ese día y todas fueron aprobadas.

## Cómo leerla

| Si eres… | Empieza por |
|---|---|
| Usuario de la aplicación | 13 · Manual de usuario de tu rol: [agente](13-manual-de-usuario-agente.md), [supervisor](13-manual-de-usuario-supervisor.md) o [administrador](13-manual-de-usuario-administrador.md) |
| Jurado o evaluador | [01 · Requerimientos](01-especificacion-requerimientos-ieee830.md), [19 · Historias de usuario](19-historias-de-usuario.md), [02 · Arquitectura](02-arquitectura-software-c4-y-backend.md), [16 · Guion de sustentación](16-guion-demostracion-sustentacion.md) y [20 · Guía de estudio y defensa](20-guia-de-estudio-y-defensa.md) |
| Quien instala o despliega | [06 · Manual técnico](06-manual-tecnico-instalacion-y-despliegue.md) y [17 · Diseño técnico y costos](17-diseno-tecnico-y-costos.md) |
| Desarrollador nuevo | [18 · Guía por fases](18-guia-por-fases.md), [02 · Arquitectura](02-arquitectura-software-c4-y-backend.md) y [04 · Base de datos](04-base-de-datos-diseno-y-esquema.md) |

## Documentos

### Análisis y requerimientos

| N.º | Documento | Contenido |
|---|---|---|
| 01 | [Especificación de requerimientos (IEEE 830)](01-especificacion-requerimientos-ieee830.md) | Problema, objetivos, alcance, 26 RF, 21 RNF, historias de usuario en Gherkin y trazabilidad |
| 07 | [Reglas de negocio y pruebas](07-reglas-de-negocio-y-pruebas.md) | 20 reglas de negocio, algoritmos y los 50 casos de prueba automáticos |
| 10 | [Casos de uso](10-casos-de-uso.md) | Actores, diagramas, 20 casos de uso y su especificación |
| 19 | [Historias de usuario](19-historias-de-usuario.md) | Backlog de 24 historias por épica, criterios de aceptación en Gherkin, MoSCoW, puntos y trazabilidad a RF, CU y pruebas |
| 15 | [Glosario técnico](15-glosario-tecnico.md) | Términos del BPO y técnicos, catálogos, límites y fórmulas |

### Diseño

| N.º | Documento | Contenido |
|---|---|---|
| 02 | [Arquitectura de software, C4 y backend](02-arquitectura-software-c4-y-backend.md) | Arquitectura por capas, contexto, contenedores, componentes, despliegue en AWS, endpoints y eventos WebSocket |
| 03 | [Arquitectura del frontend y roles](03-arquitectura-frontend-y-roles.md) | React, estructura, RBAC, reglas de visibilidad y accesibilidad |
| 04 | [Base de datos: diseño y esquema](04-base-de-datos-diseno-y-esquema.md) | Modelo relacional, diccionario de datos, índices, triggers y permisos |
| 08 | [Modelo entidad-relación](08-modelo-entidad-relacion.md) | Diagramas ER, cardinalidades y justificación del diseño |
| 09 | [Mapa de navegación](09-mapa-de-navegacion.md) | Páginas por rol, rutas, llamadas a la API y eventos en vivo |
| 11 | [Diagrama de clases](11-diagrama-de-clases.md) | Modelo de dominio y arquitectura por capas |
| 12 | [Diagramas de secuencia](12-diagramas-de-secuencia.md) | Login, publicar, confirmar, tomar solicitud, conversar (chat) y recordatorios |
| 21 | [Manual de identidad visual](21-manual-de-identidad-visual.md) | Nombre, personalidad, logo y su porqué, paleta con tokens y contraste, tipografía, iconos y aplicación en la interfaz |
| 17 | [Diseño técnico y costos](17-diseno-tecnico-y-costos.md) | Decisiones de arquitectura, Redis, dimensionamiento, infraestructura AWS y costos detallados |

### Calidad, seguridad y operación

| N.º | Documento | Contenido |
|---|---|---|
| 05 | [Políticas de seguridad, resiliencia y calidad](05-politicas-seguridad-resiliencia-y-calidad.md) | ISO 25010, capas de seguridad (defensa en profundidad), IAM, Ley 1581, recuperación ante fallos y OWASP API Top 10, copias de seguridad y estado real de los controles |
| 06 | [Manual técnico de instalación y despliegue](06-manual-tecnico-instalacion-y-despliegue.md) | Docker Compose, variables de entorno, minikube, AWS, CI/CD y solución de problemas |
| 14 | [Plan y reporte de pruebas (ISO 25010)](14-plan-y-reporte-de-pruebas-iso25010.md) | Estrategia, reporte de ejecución, plan de pruebas manuales y trazabilidad |
| 18 | [Guía por fases](18-guia-por-fases.md) | Qué se construyó en cada fase, cómo probarlo y qué aprender |

### Usuario y sustentación

| N.º | Documento | Contenido |
|---|---|---|
| 13 | Manual de usuario: [agente](13-manual-de-usuario-agente.md), [supervisor](13-manual-de-usuario-supervisor.md) y [administrador](13-manual-de-usuario-administrador.md) | Un manual por rol con capturas de pantalla |
| 16 | [Guion de demostración para la sustentación](16-guion-demostracion-sustentacion.md) | Lista de chequeo, 5 escenarios y preguntas frecuentes del jurado |
| 20 | [Guía de estudio y defensa](20-guia-de-estudio-y-defensa.md) | Ficha técnica, arquitectura, capas de seguridad, reglas críticas, tiempo real, pruebas y banco de 20 preguntas con respuesta |

## Carpetas

| Carpeta | Contenido |
|---|---|
| [`api/`](api) | `openapi_alza.yaml`: contrato OpenAPI 3.0.3 de los 25 endpoints |
| [`requerimientos/`](requerimientos) | `Matriz_de_requerimientos_Alza.xlsx` (v2.1): portada, resumen con indicadores, RF, RNF, historias de usuario, reglas de negocio, requisitos de información, trazabilidad RF → HU → CU → prueba, matriz RF × CU × clases, catálogo de pruebas, alcance futuro y control de cambios. La genera [`requerimientos/fuentes/matriz.py`](requerimientos/fuentes/matriz.py). Además, `Historias_de_usuario_Alza.xlsx`: el backlog en una tabla (una fila por historia) y los 67 criterios de aceptación en Gherkin, uno por fila; lo genera [`requerimientos/fuentes/historias.py`](requerimientos/fuentes/historias.py) |
| [`diagramas/`](diagramas) | 26 diagramas (arquitectura por capas, capas de seguridad, C4, despliegue, casos de uso, clases, secuencia, estados, navegación, ER, relacional completo y por módulo, y flujos), con sus fuentes en [`diagramas/fuentes`](diagramas/fuentes) |
| [`manual/`](manual) | Manuales de usuario maquetados por rol (agente, supervisor y administrador, en ODT y PDF) y las 19 capturas del diseño actual (tema claro y oscuro) que usan los PDF y los documentos 13. Los genera [`manual/fuentes/manuales.py`](manual/fuentes/manuales.py) |
| [`presentacion/`](presentacion) | Presentación de la sustentación (ODP con fuentes incrustadas y PDF), minimalista y de ideas clave: problemática, objetivos, alcance, entregables, modelos de datos, recursos y seguridad. La genera [`presentacion/fuentes/presentacion.py`](presentacion/fuentes/presentacion.py) |
| [`branding/`](branding) | Logo (isotipo y horizontal, para fondo claro y oscuro), favicon y guía de marca 3.0 en PDF; su versión en texto es el documento 21 (fuente en [`branding/fuentes`](branding/fuentes)) |

## Mantener la documentación al día

| Si cambia… | Actualiza… |
|---|---|
| `db/migrations/*.sql` | 04, 08, `diagramas/fuentes/modelos.py`, `clases_dominio.mmd` y el modelo relacional |
| Una ruta de `apps/api/src/routes` | 02 (catálogo de endpoints), 09 y `api/openapi_alza.yaml` |
| Una prueba en `apps/*/test` | 07 y 14 |
| Una pantalla de `apps/web` | 03, 09, 13, las capturas y los manuales en ODT |
| Un requisito | 01, 10, 19 y `requerimientos/fuentes/matriz.py` (luego regenera la matriz) |
| La infraestructura o los precios de AWS | 06 y 17 |
