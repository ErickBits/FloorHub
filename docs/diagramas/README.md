# Diagramas de Alza

Hay dos familias de diagramas:

1. **Diagramas de modelo y de flujo** en SVG (vectorial, editable) y PNG (para documentos y presentaciones). Los cuatro del modelo de datos los genera [`fuentes/modelos.py`](fuentes/modelos.py); los de flujo están dibujados directamente en SVG.
2. **Diagramas de arquitectura y UML**, escritos en Mermaid. Su fuente está en [`fuentes/`](fuentes) (`.mmd`) y se renderizan a PNG.

Los 26 diagramas tienen además una página en Markdown para la wiki de Taiga en [`taiga/`](taiga): tablas con el contenido del diagrama y la imagen enlazada desde GitHub. Taiga no dibuja Mermaid, por eso la página usa el PNG. Las imágenes solo se ven después de hacer push a `main`.

## 1. Modelo, flujos, arquitectura y seguridad (SVG)

| Diagrama | Archivo | Qué muestra |
|---|---|---|
| Entidad-relación | [`entidad-relacion.svg`](entidad-relacion.svg) | Modelo conceptual en notación de Chen: 6 entidades, sus atributos y las relaciones con cardinalidad. |
| Relacional | [`modelo-relacional.svg`](modelo-relacional.svg) | Las 10 tablas de PostgreSQL con columnas, tipos, PK, FK y reglas, coloreadas por módulo. |
| MER · Seguridad y administración | [`mer-seguridad-administracion.svg`](mer-seguridad-administracion.svg) | Usuarios, roles, campañas, equipos y supervisores, con sus reglas de seguridad. |
| MER · Operación | [`mer-operacion.svg`](mer-operacion.svg) | Comunicados con confirmación y cola de ayuda con conversación. |
| Flujo general | [`flujo-general.svg`](flujo-general.svg) | Inicio de sesión, validaciones y funciones según el rol. |
| Flujo de comunicados | [`flujo-comunicados.svg`](flujo-comunicados.svg) | Publicación, confirmación y recordatorios, con carriles por actor. |
| Flujo de ayuda | [`flujo-ayuda.svg`](flujo-ayuda.svg) | Levantar la mano, tomar, conversar en el chat hasta resolver, con carriles por actor. |
| Arquitectura por capas | [`arquitectura-capas.svg`](arquitectura-capas.svg) | Presentación, borde, aplicación y datos, con el flujo REST y el de eventos en vivo. Se usa en [02](../02-arquitectura-software-c4-y-backend.md). |
| Capas de seguridad | [`capas-seguridad.svg`](capas-seguridad.svg) | Defensa en profundidad: cinco capas, sus controles y dónde están en el código. Se usa en [05](../05-politicas-seguridad-resiliencia-y-calidad.md). |

Los diagramas del modelo reflejan `db/migrations/001_initial_schema.sql` y `002_help_request_replies.sql`. Si cambia el esquema, actualiza `TABLES` en `fuentes/modelos.py` y vuelve a generarlos (los de arquitectura y seguridad salen de `fuentes/arquitectura.py`):

```bash
python3 fuentes/modelos.py && python3 fuentes/arquitectura.py
for f in entidad-relacion modelo-relacional mer-* arquitectura-capas capas-seguridad; do f=${f%.svg}; rsvg-convert -w 2400 -b white "$f.svg" -o "$f.png"; done
```

Los colores distinguen los tres módulos (índigo para seguridad y administración, violeta para comunicados y turquesa para la cola de ayuda); son colores de categoría, independientes de la paleta de la interfaz descrita en la [guía de marca](../branding/guia-de-marca.pdf). Usan la fuente Inter.

## 2. Arquitectura y UML (Mermaid)

| Diagrama | Imagen | Fuente | Se usa en |
|---|---|---|---|
| C4 · Contexto | [`c4_contexto.png`](c4_contexto.png) | [`c4_contexto.mmd`](fuentes/c4_contexto.mmd) | [02](../02-arquitectura-software-c4-y-backend.md) |
| C4 · Contenedores | [`c4_contenedores.png`](c4_contenedores.png) | [`c4_contenedores.mmd`](fuentes/c4_contenedores.mmd) | [02](../02-arquitectura-software-c4-y-backend.md) |
| C4 · Componentes de la API | [`c4_componentes_api.png`](c4_componentes_api.png) | [`c4_componentes_api.mmd`](fuentes/c4_componentes_api.mmd) | [02](../02-arquitectura-software-c4-y-backend.md) |
| Despliegue en AWS | [`despliegue_aws.png`](despliegue_aws.png) | [`despliegue_aws.mmd`](fuentes/despliegue_aws.mmd) | [02](../02-arquitectura-software-c4-y-backend.md) |
| Casos de uso · Agente | [`cu_agente.png`](cu_agente.png) | [`cu_agente.mmd`](fuentes/cu_agente.mmd) | [10](../10-casos-de-uso.md) |
| Casos de uso · Supervisor | [`cu_supervisor.png`](cu_supervisor.png) | [`cu_supervisor.mmd`](fuentes/cu_supervisor.mmd) | [10](../10-casos-de-uso.md) |
| Casos de uso · Administrador | [`cu_administracion.png`](cu_administracion.png) | [`cu_administracion.mmd`](fuentes/cu_administracion.mmd) | [10](../10-casos-de-uso.md) |
| Clases · Dominio | [`clases_dominio.png`](clases_dominio.png) | [`clases_dominio.mmd`](fuentes/clases_dominio.mmd) | [11](../11-diagrama-de-clases.md) |
| Clases · Capas | [`clases_capas.png`](clases_capas.png) | [`clases_capas.mmd`](fuentes/clases_capas.mmd) | [11](../11-diagrama-de-clases.md) |
| Secuencia · Iniciar sesión | [`sec_login.png`](sec_login.png) | [`sec_login.mmd`](fuentes/sec_login.mmd) | [12](../12-diagramas-de-secuencia.md) |
| Secuencia · Publicar comunicado | [`sec_publicar_comunicado.png`](sec_publicar_comunicado.png) | [`sec_publicar_comunicado.mmd`](fuentes/sec_publicar_comunicado.mmd) | [12](../12-diagramas-de-secuencia.md) |
| Secuencia · Confirmar lectura | [`sec_confirmar.png`](sec_confirmar.png) | [`sec_confirmar.mmd`](fuentes/sec_confirmar.mmd) | [12](../12-diagramas-de-secuencia.md) |
| Secuencia · Tomar solicitud | [`sec_tomar_solicitud.png`](sec_tomar_solicitud.png) | [`sec_tomar_solicitud.mmd`](fuentes/sec_tomar_solicitud.mmd) | [12](../12-diagramas-de-secuencia.md) |
| Secuencia · Conversar (chat) | [`sec_conversar.png`](sec_conversar.png) | [`sec_conversar.mmd`](fuentes/sec_conversar.mmd) | [12](../12-diagramas-de-secuencia.md) |
| Secuencia · Recordatorios | [`sec_recordatorios.png`](sec_recordatorios.png) | [`sec_recordatorios.mmd`](fuentes/sec_recordatorios.mmd) | [12](../12-diagramas-de-secuencia.md) |
| Estados de una solicitud | [`estados_solicitud.png`](estados_solicitud.png) | [`estados_solicitud.mmd`](fuentes/estados_solicitud.mmd) | [04](../04-base-de-datos-diseno-y-esquema.md), [12](../12-diagramas-de-secuencia.md) |
| Mapa de navegación | [`mapa_navegacion.png`](mapa_navegacion.png) | [`mapa_navegacion.mmd`](fuentes/mapa_navegacion.mmd) | [03](../03-arquitectura-frontend-y-roles.md), [09](../09-mapa-de-navegacion.md) |

### Volver a generar las imágenes

Desde esta carpeta:

```bash
for f in fuentes/*.mmd; do
  npx -y @mermaid-js/mermaid-cli -c fuentes/_config.json -b white -s 2 -i "$f" -o "$(basename "$f" .mmd).png"
done
```

`fuentes/_config.json` aplica los colores de la marca. Dentro de un mensaje de un diagrama de secuencia no uses `;`: Mermaid lo interpreta como fin de instrucción.

## Resto de la documentación

El índice completo está en [`../README.md`](../README.md).
