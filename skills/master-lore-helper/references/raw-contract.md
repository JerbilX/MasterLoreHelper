# Contrato de Insumos Raw para Adaptadores Externos (`raw-contract.md`)

Contrato mínimo de metadatos para insumos `raw` producidos por adaptadores externos especializados (parseo de logs de chat, análisis visual de imágenes, procesamiento de video) y entregados al vault.

## 1. Restricción del Vault Git Liviano

- El vault almacena **únicamente texto o Markdown estructurado**.
- **Prohibido** incrustar o copiar binarios pesados (imágenes, audio, video, adjuntos binarios) dentro de `<vault>/Raw/` ni en el resto del vault.
- Un adaptador de imágenes o video debe entregar el **texto derivado** (descripción visual, OCR, transcripción, resumen literal de fotogramas) en Markdown, no el archivo original. Si se requiere trazabilidad del binario, usar `referencia_externa` fuera del vault.

## 2. Frontmatter Mínimo

Los insumos de adaptadores externos se guardan en `Raw/a-procesar/` con el mismo naming de [vault-layout.md](vault-layout.md) y un frontmatter YAML con estas claves:

| Clave | Obligatoria | Descripción |
| :--- | :--- | :--- |
| `origen` | Sí | Identificador del adaptador o proceso que generó el insumo (ej.: `adaptador-log-chat`, `analisis-visual`, `procesamiento-video`). |
| `tipo_fuente` | Sí | Naturaleza del insumo original: `chat-log`, `imagen`, `video` u otro valor explícito del adaptador. |
| `fecha` | Sí (una de `fecha`/`sesion`) | Fecha de la fuente en formato `YYYY-MM-DD`, o `pendiente` si se desconoce. |
| `sesion` | Sí (una de `fecha`/`sesion`) | Identificador de la sesión o lote de origen, o `pendiente` si se desconoce. |
| `hash` | No | Checksum del archivo o log original (ej.: `sha256:<hex>`), opcional. |
| `referencia_externa` | No | Puntero al origen fuera del vault (ruta relativa al sistema de origen, URL o ID), opcional. |

Reglas de metadatos:

- Se exige al menos uno de `fecha` o `sesion`. Si el adaptador desconoce el valor, escribir `pendiente`; **nunca inventar** fechas, sesiones, hashes ni referencias.
- Si ambos (`fecha` y `sesion`) son desconocidos, registrar `pendiente` en ambos y tratarlo como dato faltante a confirmar con el usuario.
- `hash` y `referencia_externa` son opcionales; usar uno o ambos si el adaptador puede aportarlos sin inventar.
- Las claves son la fuente de verdad para trazabilidad; no agregar metadatos ficcionales.

## 3. Inmutabilidad del Cuerpo

- El cuerpo Markdown entregado por el adaptador se guarda **íntegro y literal**, sin ediciones, resúmenes, correcciones ni recortes.
- El único movimiento permitido es de `Raw/a-procesar/` a `Raw/procesado/` al finalizar el procesamiento, conservando el contenido original.
- Correcciones, ampliaciones y extracciones se registran en `Cronicas/` y `Mundo/`, nunca en `Raw/`.
- No borrar ni sobrescribir archivos crudos.

## 4. Coexistencia con Texto Directo en Chat

- El texto narrativo pegado o dictado directamente en chat se guarda **literal en `Raw/a-procesar/` sin frontmatter**, sin exigir este contrato.
- Ambos tipos de insumo (texto directo en chat e insumo de adaptador externo) comparten la inmutabilidad del cuerpo y el ciclo `a-procesar/` → `procesado/`.
- Un insumo ya persistido en el vault (ej.: `Cronicas/` o `Ideas.md`) no se duplica en `Raw/`.

## 5. Testigo por Sesión (`raw-witness.md`)

Cada sesión de la carpeta externa de sesiones (`<sessions>`) puede tener un **archivo testigo** que registra qué archivos de esa sesión fueron tomados como `raw` y cuáles no, sin duplicar ni reemplazar la inmutabilidad de `<vault>/Raw/`.

### Ubicación y Naming

- Ruta fija: `<sessions>/<sesion>/raw-witness.md`.
- Un testigo por carpeta de sesión; `<sesion>` en `kebab-case` ASCII, consistente con el identificador usado en el frontmatter (`sesion`).
- El testigo es metadato de control: **nunca** se ingiere como insumo `raw` ni se copia al vault.
- Si la sesión no tiene testigo, no crearlo ni suponer su contenido; crearlo solo tras una ingesta manual confirmada por el usuario (ver [SKILL.md](../SKILL.md)).

### Esquema Mínimo

Frontmatter YAML:

| Clave | Obligatoria | Descripción |
| :--- | :--- | :--- |
| `tipo` | Sí | Valor fijo `raw-witness`. |
| `sesion` | Sí | Identificador de la sesión en `kebab-case`; si se desconoce, `pendiente`. |
| `actualizado` | Sí | Fecha `YYYY-MM-DD` o timestamp ISO 8601 de la última actualización; si no aplica o se desconoce, `pendiente`. |

Cuerpo Markdown con dos listas explícitas (tablas estructuradas):

1. **Archivos tomados como `raw`:**

   | Columna | Obligatoria | Descripción |
   | :--- | :--- | :--- |
   | `archivo` | Sí | Nombre o ruta relativa dentro de `<sessions>/<sesion>/`. |
   | `referencia` / `hash` | No | Referencia externa o checksum (`sha256:<hex>`); usar `pendiente` si no se conoce, nunca inventar. |
   | `estado` | Sí | `a-procesar` o `procesado`. |
   | `destino` | Sí | Ruta en el vault: `Raw/a-procesar/...` o `Raw/procesado/...`. |

2. **Archivos no tomados:**

   | Columna | Obligatoria | Descripción |
   | :--- | :--- | :--- |
   | `archivo` | Sí | Nombre o ruta relativa dentro de `<sessions>/<sesion>/`. |
   | `estado` | Sí | `pendiente` o `descartado`. |
   | `motivo` | No | Motivo explícito de no tomarlo o de dejarlo pendiente. |

Reglas de registro:

- Registrar solo hechos confirmados; cualquier dato faltante (fecha, hash, sesión, motivo) se marca `pendiente`.
- Al mover un `raw` de `Raw/a-procesar/` a `Raw/procesado/`, actualizar su fila (`estado` y `destino`) sin borrar el registro.
- No listar el propio `raw-witness.md` en ninguna de las dos listas.

### Invariantes ante Cambios en la Carpeta Externa

- **Archivo nuevo:** presente en `<sessions>/<sesion>/` pero ausente del testigo → tratarlo como `pendiente`, nunca ingerirlo automáticamente; requiere selección y confirmación manual del usuario.
- **Archivo faltante:** registrado en el testigo pero ya no presente en `<sessions>/<sesion>/` → no borrar la fila ni el registro; reportar la diferencia y preguntar al usuario.
- **Archivo modificado:** registrado con un `hash` que ya no coincide con el archivo actual → no asumir re-ingesta automática ni sobrescribir `Raw/`; reportar la diferencia y preguntar al usuario.
- Toda diferencia entre el testigo y la carpeta externa se expone antes de mutar el vault; nunca se resuelve por suposición.

### Ejemplo Neutro de Testigo

```markdown
---
tipo: raw-witness
sesion: sesion-ejemplo-01
actualizado: 2026-01-15
---

# Testigo Raw — sesion-ejemplo-01

## Archivos tomados como raw

| archivo | referencia / hash | estado | destino |
| :--- | :--- | :--- | :--- |
| log-chat.md | sha256:<hex-del-origen> | procesado | Raw/procesado/2026-01-15-sesion-ejemplo-01.md |
| resumen-visual.md | pendiente | a-procesar | Raw/a-procesar/2026-01-16-escena-ejemplo.md |

## Archivos no tomados

| archivo | estado | motivo |
| :--- | :--- | :--- |
| notas-sueltas.md | pendiente | Sin confirmación explícita del usuario |
| borrador-descartado.md | descartado | Duplicado de una crónica ya archivada |
```

## 6. Ejemplo Neutro

```markdown
---
origen: adaptador-log-chat
tipo_fuente: chat-log
fecha: 2026-01-15
sesion: sesion-ejemplo-01
hash: "sha256:<hex-del-origen>"
referencia_externa: logs/sesion-ejemplo-01.txt
---
# Log de sesión de ejemplo

Personaje A: Texto literal del primer mensaje.
Personaje B: Texto literal del segundo mensaje.
```

Ejemplo sin metadatos opcionales:

```markdown
---
origen: analisis-visual
tipo_fuente: imagen
fecha: pendiente
sesion: sesion-ejemplo-02
---
Descripción visual literal entregada por el adaptador para la escena de ejemplo.
```
