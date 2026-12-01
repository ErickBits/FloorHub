# Manual de Identidad Visual — Alza

**Versión:** 3.0 · diciembre de 2026 · **Versión maquetada:** [branding/guia-de-marca.pdf](branding/guia-de-marca.pdf)

Este manual explica qué es la marca Alza, por qué se ve como se ve y cómo aplicarla sin romperla. Los colores y medidas son los mismos que usa la interfaz (`apps/web/src/styles.css`), así que lo que aquí se describe es lo que el usuario ve.

---

## Tabla de contenido

1. [La marca](#1-la-marca)
2. [El logo](#2-el-logo)
3. [Color](#3-color)
4. [Tipografía](#4-tipografía)
5. [Iconografía y forma](#5-iconografía-y-forma)
6. [Aplicación en la interfaz](#6-aplicación-en-la-interfaz)
7. [Archivos de la marca](#7-archivos-de-la-marca)

---

## 1. La marca

### El nombre

**Alza** viene de *alzar la mano*: el gesto con el que un agente pide ayuda en el piso de operaciones, y la función central del producto. Es corto, se pronuncia igual en español y en inglés y funciona como verbo dentro de la interfaz («Alza la mano», «3 solicitudes en espera»).

### Personalidad

| Es | No es |
|---|---|
| Firme y rápida: lo urgente se atiende ya | Alarmista: no grita para todo |
| Cercana: tutea y habla corto | Informal o en jerga |
| Confiable: cada confirmación queda registrada | Fría o burocrática |

### Tono de voz

- **Directo:** los botones dicen la acción («Tomar», «Leí y entendí», «Publicar comunicado»).
- **Cercano:** tuteo y frases cortas, siempre en español.
- **Calmado:** los errores explican qué pasó y qué hacer, sin culpar («Otro supervisor ya tomó esta solicitud»).

## 2. El logo

### El porqué del logo

El isotipo es la **cabeza de un tigre rugiendo** sobre un mosaico espresso de esquinas redondeadas.

- **La boca abierta forma la «A» de Alza** y la fila de dientes es su travesaño: el nombre está dentro del símbolo.
- **El rugido** es la voz que se alza para pedir ayuda y la respuesta firme del equipo que la atiende.
- **El tigre** transmite fuerza y atención, valores de un piso que no puede dejar pasar lo urgente.
- **Ojos rasgados y colmillos** le dan carácter fiero; se evitó deliberadamente un estilo de mascota tierna.

### Versiones

| Versión | Archivo | Uso |
|---|---|---|
| Isotipo | [`branding/logo.svg`](branding/logo.svg) | Favicon, avatar de la app, espacios cuadrados |
| Horizontal · fondo claro | [`branding/logo-horizontal-claro.svg`](branding/logo-horizontal-claro.svg) | Documentos, presentaciones, fondos blancos |
| Horizontal · fondo oscuro | [`branding/logo-horizontal-oscuro.svg`](branding/logo-horizontal-oscuro.svg) | Franja espresso de la app, portadas oscuras |

El logotipo usa **Inter ExtraBold (800)**. La «A» va en terracota (`#C2410C` en claro, `#FB923C` en oscuro) para repetir la A de la boca del tigre; el resto de la palabra va en tinta o en blanco.

### Reglas de uso

- **Área de protección:** deja libre alrededor del logo al menos la mitad de la altura del isotipo.
- **Tamaño mínimo:** 24 px de alto en pantalla y 8 mm impreso. Por debajo de 32 px la «A» de la boca deja de leerse: a ese tamaño el isotipo funciona solo como icono.
- **Fondo:** la versión clara sobre blanco o piedra; la oscura sobre espresso o negro.

### Usos incorrectos

- Deformar el logo (estirarlo o comprimirlo).
- Cambiar sus colores o aplicarle filtros.
- Rotarlo o inclinarlo.
- Usar la versión clara sobre fondos de color o sobre fotografías.
- Separar el tigre de su mosaico espresso.

## 3. Color

### Paleta «Brasa»

La marca usa una armonía **análoga cálida** (ámbar, naranja y terracota, vecinos en el círculo cromático) sobre neutros de piedra y una franja espresso.

| Color | Hex | Papel | Token CSS |
|---|---|---|---|
| Terracota | `#C2410C` | Primario: botones, enlaces, foco | `--primary` |
| Espresso | `#3A1D13` | Franja superior y barra | `--hero-bg`, `--topbar-bg` |
| Ámbar | `#FBBF24` → `#F97316` | Acento: pestaña activa, degradados | — |
| Ciruela | `#86198F` | Apoyo: rol administrador | `--accent` |
| Piedra | `#F6F3EF` | Fondo del tema claro | `--bg` |

**Degradado de marca:** `#F59E0B` → `#EA580C` → `#B9381A`, solo en el isotipo y en acentos pequeños.

### Colores de estado

Como la marca es cálida, los estados se separan por **tono y función**, y siempre van con icono o texto, nunca solo con color:

| Estado | Relleno | Texto | Regla |
|---|---|---|---|
| Crítico | `#E11D48` | `#BE123C` | Carmesí, más rosado que la marca |
| Atención | `#EAB308` | `#855009` | Ocre-amarillo, **nunca naranja**, para no confundirse con la marca |
| Éxito | `#059669` | `#047857` | Esmeralda, el único color frío de la paleta |
| Información | `#FDF0E7` | `#A3360C` | Terracota suave |

### Proporción recomendada

60 % neutros (piedra y blanco), 30 % espresso en franjas y encabezados, 10 % terracota y ámbar en acciones y acentos.

### Tema claro y tema oscuro

Cada color es una variable CSS con un valor para cada tema. El usuario cambia con el botón sol/luna; la elección se recuerda y, la primera vez, se respeta la del sistema operativo.

| Token | Claro | Oscuro |
|---|---|---|
| Fondo (`--bg`) | `#F6F3EF` | `#110C0A` |
| Tarjeta (`--surface`) | `#FFFFFF` | `#1A1310` |
| Texto (`--text`) | `#1F1712` | `#F4ECE5` |
| Secundario (`--muted`) | `#6E5F54` | `#A8988B` |
| Primario (`--primary`) | `#C2410C` | `#C4461A` |

### Legibilidad (contraste WCAG 2.1)

Todos los pares de texto y fondo cumplen **AA (≥ 4,5:1)**:

| Par | Contraste |
|---|---|
| Texto sobre tarjeta, tema claro | 17,7 : 1 |
| Secundario sobre tarjeta, tema claro | 6,1 : 1 |
| Texto blanco sobre botón primario, tema claro | 5,2 : 1 |
| Texto sobre tarjeta, tema oscuro | 15,7 : 1 |
| Secundario sobre tarjeta, tema oscuro | 6,6 : 1 |
| Texto blanco sobre botón primario, tema oscuro | 5,0 : 1 |

## 4. Tipografía

**Inter** es la única familia: una sans serif diseñada para pantallas, con números tabulares para contadores y tiempos. Si no está instalada, la app usa Segoe UI o la fuente del sistema (la CSP no permite cargar fuentes externas).

| Nivel | Tamaño | Peso | Uso |
|---|---|---|---|
| Título de página | 26 px | Bold 700 | Encabezado de cada página |
| Título de tarjeta | 16 px | SemiBold 650 | Encabezado de cada tarjeta |
| Texto de lectura | 15 px | Regular 400 | Mensajes y formularios |
| Indicador y etiqueta | 12 px | SemiBold, mayúsculas, +5 % de espaciado | Indicadores de la franja |
| Logotipo | — | ExtraBold 800 | Solo en el nombre Alza |

## 5. Iconografía y forma

- **Iconos de trazo** de 1,8 px, esquinas redondeadas, cuadrícula de 24 px, dibujados en línea en `Icon.jsx` (sin dependencias).
- **Un icono acompaña siempre a un texto**: nunca reemplaza la etiqueta.
- **Radios:** 10 px en controles, 14–18 px en tarjetas, 999 px en insignias y avatares.
- **Espaciado** en múltiplos de 4 px: 24 px entre tarjetas, 14 px entre indicadores.
- **Movimiento:** entrada escalonada (10 px, 0,5 s) con curva de salida suave; pulso solo en lo que exige acción (críticos sin confirmar y conexión). Todo se desactiva con «reducir movimiento».

## 6. Aplicación en la interfaz

- **Barra superior** espresso con el logo, un módulo por pestaña con contador en vivo y la pestaña activa subrayada en ámbar.
- **Franja de página** espresso con resplandor ámbar: subpáginas, título e indicadores.
- **Tarjetas** blancas superpuestas a la franja; en pantallas anchas, dos columnas.
- **Un solo botón primario** (terracota) por vista.
- **Borde izquierdo de color** para la prioridad: carmesí (cliente difícil), ocre (aprobación) y terracota (duda de proceso).
- **Foco visible:** anillo terracota de 4 px en campos, botones y enlaces.

Las capturas de cada pantalla están en los manuales de usuario (`docs/manual/capturas`).

## 7. Archivos de la marca

| Archivo | Contenido |
|---|---|
| [`branding/guia-de-marca.pdf`](branding/guia-de-marca.pdf) | Guía maquetada de 6 páginas: portada, logo, color, tipografía, componentes y composición |
| [`branding/guia-de-marca.png`](branding/guia-de-marca.png) | Las 6 páginas en una lámina |
| [`branding/fuentes/guia-de-marca.html`](branding/fuentes/guia-de-marca.html) | Fuente de la guía (se exporta con Chromium) |
| `branding/logo*.svg` y `.png` | Isotipo y logos horizontales |
| `apps/web/src/components/Logo.jsx` | El isotipo como componente de React |
| `apps/web/src/styles.css` | Los tokens de color de ambos temas |
