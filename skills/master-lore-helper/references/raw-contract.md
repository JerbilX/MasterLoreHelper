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

## 5. Ejemplo Neutro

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
