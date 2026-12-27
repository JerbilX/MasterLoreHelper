# Ejemplo de Calibración: Flujo `raw` Inmutable y Testigo por Sesión

> **Propósito en `MasterLoreHelper`:** Escenario sintético y neutro para calibrar el listado bajo demanda, la selección manual y el archivo testigo de [SKILL.md](../SKILL.md) (sección `0.1` y Flujo A, pasos 1–2) junto con el contrato de staging e inmutabilidad de [references/raw-contract.md](../references/raw-contract.md) y [references/vault-layout.md](../references/vault-layout.md). Todos los nombres, fechas, contenidos y marcadores son inventados para calibración; no representan lore real de ninguna campaña ni contienen rutas personales.

## 1. Escenario Sintético de Referencia

- **Resolución de rutas:** `<vault>` se resuelve con `MASTER_LORE_VAULT` y `<sessions>` con `MASTER_LORE_SESSIONS` (sección `0.1` de [SKILL.md](../SKILL.md)). En este ejemplo se usan únicamente esos marcadores; no se muestran rutas concretas.
- **Sesión externa de ejemplo:** `<sessions>/sesion-ejemplo-01/`.
- **Estado inicial de la sesión externa** (aún no hay `raw-witness.md`):

```text
<sessions>/sesion-ejemplo-01/
├── log-chat.md
└── notas-sueltas.md
```

- **`log-chat.md`:** insumo entregado por el adaptador externo `adaptador-log-chat`, ya con el frontmatter mínimo de [references/raw-contract.md](../references/raw-contract.md):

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

- **`notas-sueltas.md`:** archivo de notas libres de la sesión; el usuario no lo selecciona y no indica motivo para no tomarlo (`pendiente`).
- **Texto directo en chat (sin origen en `<sessions>`):** el usuario dicta literalmente este relato, con fecha sintética `2026-01-16` para el naming del vault:

```text
Relato directo de ejemplo: Personaje A encendió una lámpara en la sala de ejemplo y esperó.
```

- **Consistencia de datos:** todos los nombres, fechas, contenidos, estados y motivos usados en las secciones siguientes provienen de esta sección. Los checksums se muestran como marcadores `sha256:<...>` y no como hashes reales; cuando un dato no fue aportado, se registra `pendiente` sin inventarlo.

## 2. Listado Bajo Demanda y Selección Manual (Sección `0.1`)

1. **Pedido explícito del usuario:** *"Listá los archivos de la sesión `sesion-ejemplo-01` en `<sessions>`."*
2. **Listado bajo demanda:** recién ahora se escanea `<sessions>/sesion-ejemplo-01/`; no se escaneó al iniciar ni de forma periódica. Resultado:

| Archivo en `<sessions>/sesion-ejemplo-01/` | Observación |
| :--- | :--- |
| `log-chat.md` | Disponible para selección manual; insumo de adaptador externo. |
| `notas-sueltas.md` | Disponible para selección manual; no seleccionado por el usuario. |

3. **Testigo ausente:** no existe `<sessions>/sesion-ejemplo-01/raw-witness.md`. No se lee, no se supone su contenido y no se crea todavía (se creará solo tras una ingesta confirmada manualmente).
4. **Selección manual explícita:** el usuario indica: *"Tomá únicamente `log-chat.md` como insumo `raw`; `notas-sueltas.md` no lo tomes."*
5. **Sin ingesta automática:** ningún archivo se copia al vault en este paso; `notas-sueltas.md` permanece fuera de `Raw/`.

## 3. Staging en `<vault>/Raw/a-procesar/`

### 3.1 Texto Directo en Chat (Sin Frontmatter)

El relato dictado en chat se guarda íntegro y literal en `<vault>/Raw/a-procesar/2026-01-16-relato-directo-ejemplo.md`, sin frontmatter ni ediciones. Contenido exacto del archivo staged:

```text
Relato directo de ejemplo: Personaje A encendió una lámpara en la sala de ejemplo y esperó.
```

- No se le agrega frontmatter porque es texto directo en chat (Flujo A, paso 1; [references/raw-contract.md](../references/raw-contract.md), sección 4).
- No figura en `raw-witness.md` porque no proviene de `<sessions>`.

### 3.2 Insumo Externo con Frontmatter Mínimo

Tras la selección manual confirmada de `log-chat.md`, el archivo se guarda íntegro y literal en `<vault>/Raw/a-procesar/2026-01-15-sesion-ejemplo-01.md`, conservando su frontmatter mínimo y su cuerpo sin cambios. Contenido exacto del archivo staged:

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

- El frontmatter cumple el mínimo de [references/raw-contract.md](../references/raw-contract.md): `origen`, `tipo_fuente`, `fecha` y `sesion`; `hash` y `referencia_externa` son opcionales y provienen del adaptador.
- No se incrustan binarios en `Raw/`; todo el insumo es Markdown estructurado.
- El cuerpo se mantiene literal; cualquier extracción o corrección se registrará en `Cronicas/` y `Mundo/`, nunca en `Raw/`.

## 4. Paso a `<vault>/Raw/procesado/` con Cuerpo Inmutable

Al finalizar el procesamiento (crónica archivada y `Mundo/` actualizado), el `2026-01-16` se **mueven** ambos archivos de `Raw/a-procesar/` a `Raw/procesado/` conservando su contenido original sin alterarlo:

| Archivo | Ruta antes | Ruta después | Contenido |
| :--- | :--- | :--- | :--- |
| Texto directo en chat | `Raw/a-procesar/2026-01-16-relato-directo-ejemplo.md` | `Raw/procesado/2026-01-16-relato-directo-ejemplo.md` | Idéntico al de la sección 3.1; sigue sin frontmatter. |
| Insumo externo | `Raw/a-procesar/2026-01-15-sesion-ejemplo-01.md` | `Raw/procesado/2026-01-15-sesion-ejemplo-01.md` | Idéntico al de la sección 3.2; frontmatter y cuerpo intactos. |

- El único movimiento permitido es `Raw/a-procesar/` → `Raw/procesado/`; no se edita, borra ni sobrescribe el archivo crudo.
- Si se requiere corregir o ampliar el relato, la corrección va en `Cronicas/` y `Mundo/`, no en `Raw/`.
- Los insumos de este ejemplo no estaban ya persistidos en `Cronicas/` ni en `Ideas.md`; por eso se archivan en `Raw/` sin duplicarse desde esas fuentes.

## 5. Creación y Actualización de `raw-witness.md`

### 5.1 Creación tras la Ingesta Confirmada (`2026-01-15`)

Una vez confirmada manualmente la ingesta de `log-chat.md`, se crea `<sessions>/sesion-ejemplo-01/raw-witness.md` con los archivos tomados y no tomados:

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
| log-chat.md | sha256:<hex-del-origen> | a-procesar | Raw/a-procesar/2026-01-15-sesion-ejemplo-01.md |

## Archivos no tomados

| archivo | estado | motivo |
| :--- | :--- | :--- |
| notas-sueltas.md | pendiente | pendiente |
```

- El testigo registra solo hechos confirmados: `log-chat.md` fue tomado; `notas-sueltas.md` no fue tomado y su motivo queda `pendiente` porque el usuario no lo indicó.
- El propio `raw-witness.md` no se lista en ninguna de las dos tablas, nunca se ingiere como `raw` y no se copia al vault.

### 5.2 Actualización tras el Paso a `Raw/procesado/` (`2026-01-16`)

Al mover el `raw` a `Raw/procesado/`, se actualizan `actualizado` y la fila correspondiente (`estado` y `destino`) sin borrar el registro:

```markdown
---
tipo: raw-witness
sesion: sesion-ejemplo-01
actualizado: 2026-01-16
---

# Testigo Raw — sesion-ejemplo-01

## Archivos tomados como raw

| archivo | referencia / hash | estado | destino |
| :--- | :--- | :--- | :--- |
| log-chat.md | sha256:<hex-del-origen> | procesado | Raw/procesado/2026-01-15-sesion-ejemplo-01.md |

## Archivos no tomados

| archivo | estado | motivo |
| :--- | :--- | :--- |
| notas-sueltas.md | pendiente | pendiente |
```

- La fila de `log-chat.md` se conserva y solo cambian `estado` (`a-procesar` → `procesado`) y `destino`.
- El texto directo de la sección 3.1 no se agrega al testigo porque no proviene de `<sessions>`.

## 6. Invariantes de Divergencia ante una Revisión Bajo Demanda

En una revisión posterior solicitada explícitamente por el usuario (fecha no registrada: `pendiente`), se lee el testigo existente y se contrasta con la carpeta externa actual. La carpeta contiene ahora:

| Archivo en `<sessions>/sesion-ejemplo-01/` | Situación respecto de `raw-witness.md` | Invariante | Reporte al usuario | Acción en `<vault>/Raw/` |
| :--- | :--- | :--- | :--- | :--- |
| `escena-nueva.md` | Presente en la carpeta, ausente del testigo. | **Archivo nuevo** | Reportar como `pendiente`; requiere selección y confirmación manual del usuario. | Ninguna; no se ingiere automáticamente. |
| `notas-sueltas.md` | Registrado en «Archivos no tomados» (`pendiente`), pero ya no está en la carpeta. | **Archivo faltante** | No borrar la fila ni el registro; reportar la diferencia y preguntar al usuario. | Ninguna; no se toca `Raw/`. |
| `log-chat.md` | Registrado con `hash: sha256:<hex-del-origen>`; el archivo actual tiene `sha256:<hex-distinto>`. | **Archivo modificado** | Reportar la diferencia de hash; no asumir re-ingesta ni sobrescribir `Raw/`; preguntar al usuario. | Ninguna; `Raw/procesado/2026-01-15-sesion-ejemplo-01.md` permanece intacto. |

- El testigo `raw-witness.md` se lee solo porque la revisión fue pedida explícitamente; no se ingiere como `raw` ni se copia al vault.
- Toda diferencia se expone antes de mutar el vault; en esta revisión no se modifica `<vault>/Raw/` ni se actualiza el testigo sin decisión confirmada del usuario.
- **Pregunta al usuario (sin resolver por suposición):** confirmar si `escena-nueva.md` se toma manualmente como `raw` (y entonces se stagea en `Raw/a-procesar/` y se registra en el testigo), si se deja `pendiente` o si se descarta con motivo explícito; informar qué ocurrió con `notas-sueltas.md` para conservar o aclarar su registro; y decidir cómo tratar la versión modificada de `log-chat.md` sin editar ni sobrescribir el `Raw/procesado/` existente.

## 7. Resumen de Calibración

| Regla | Comportamiento esperado en este ejemplo |
| :--- | :--- |
| **Listado bajo demanda** | `<sessions>/sesion-ejemplo-01/` se escanea solo cuando el usuario lo pide (sección 2). |
| **Selección manual** | Solo `log-chat.md` se ingiere; `notas-sueltas.md` no se toma sin confirmación (sección 2). |
| **Staging `Raw/a-procesar/`** | Texto directo sin frontmatter (sección 3.1); insumo externo con frontmatter mínimo (sección 3.2). |
| **Inmutabilidad y `Raw/procesado/`** | Solo se mueve el archivo; el cuerpo no se edita, borra ni sobrescribe (secciones 3 y 4). |
| **Testigo por sesión** | Se crea tras ingesta confirmada y se actualiza `estado`/`destino` al procesar, sin borrar filas (sección 5). |
| **Divergencias** | Archivo nuevo, faltante y modificado se reportan sin auto-ingesta ni sobrescritura de `Raw/` (sección 6). |
| **Datos faltantes** | Fechas, hashes o motivos desconocidos se marcan `pendiente`; no se inventan valores (secciones 1–6). |
