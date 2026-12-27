# Reglas de Extracción y Continuidad (`extraction-rules.md`)

## 1. Estados Epistémicos

Todo dato extraído debe clasificarse explícitamente:

| Estado | Significado | Cuándo usar |
| :--- | :--- | :--- |
| `aprobado` | Canon consolidado | Lore fundacional, hechos confirmados en rol o correcciones explícitas del usuario. |
| `en-prueba` | En validación | Configuraciones, escenas o hipótesis probándose actualmente. |
| `propuesta` | Borrador | Ideas de misiones, ganchos futuros o sugerencias de continuidad no jugadas aún. |
| `pendiente` | Dato faltante | Información no confirmada todavía (ej.: nombre in-game, si un personaje sabe un secreto, fecha exacta). |

**Regla de oro:** Si un dato no aparece en el insumo del usuario ni en el vault, **nunca se inventa**; se deja como `pendiente`.

## 2. Compartimentación de Conocimiento (IC vs. OOC)

Un vault de roleplay almacena la **verdad del mundo (OOC)**, pero los personajes solo actúan con lo que saben **dentro de la ficción (IC)**.

- **Visibilidad en frontmatter:**
  - `visibilidad: publica` — dato conocido o accesible en general.
  - `visibilidad: faccion:<slug>` — dato reservado únicamente a miembros de esa facción o rama (ej.: `faccion:dark-brotherhood`, `faccion:sentinel-black-candle`).
  - `visibilidad: privada:<personajes>` — dato conocido solo por una lista puntual de personajes.
- **Regla de inferencia cero:** Nunca deducir que un personaje conoce un secreto por proximidad, amistad o por estar en el mismo arco. Un personaje solo conoce un dato si:
  1. Pertenece a la facción/círculo autorizado en el canon, **o**
  2. El relato/crónica dice explícitamente que lo presenció, investigó o se lo contaron.
- **Respuestas de consulta:**
  - Por defecto, respuesta **fiel, completa y resumida**, con citas exactas y estado epistémico; el detalle íntegro o sin resumir se entrega solo si el usuario lo pide explícitamente.
  - Añadir un breve **resumen de contexto e hilos a investigar** (puntos narrativos, cabos sueltos o preguntas adicionales relevantes).
  - Si preguntan *"¿qué sabe X de Y?"*, responder filtrando estrictamente el conocimiento IC de `X`.
  - Si preguntan en OOC por diseño narrativo, separar con claridad **Verdad del mundo (OOC)** vs. **Quién lo sabe (IC)**.
  - El filtro de compartimentación aplica a la respuesta principal, al resumen de contexto y a los hilos sugeridos: nunca atribuir secretos a personajes fuera del círculo autorizado.

## 3. Categorías de Personaje y Alias

- **`pj-propio`:** Personaje controlado por el usuario del vault (puede usar plantilla completa con build/estética).
- **`pj-externo`:** Personaje controlado por **otro jugador**. No asumir ni inventar sus pensamientos, trasfondo oculto ni decisiones futuras; registrar únicamente lo confirmado o pactado en rol.
- **`npc`:** Personaje no jugador. Usar ficha liviana.
- **Alias:** Si un personaje usa identidad encubierta (ej.: `Bentaan` ↔ `Quintus Valerius`), usar un único archivo para la persona e incluir ambos nombres en `alias: [...]`, documentando qué círculo conoce cada identidad.

## 4. Manejo de Correcciones y Contradicciones de Canon

Distinguir siempre dos casos:

- **Corrección explícita:** el usuario afirma que un dato registrado es erróneo y proporciona el valor correcto (ej.: cambio de nombre, ubicación, detalle de un ritual o pertenencia a una facción).
  1. Aplicar la corrección como `aprobado` en **todos** los archivos afectados (`Personajes/`, `Facciones/`, `Locaciones/`, `Objetos-y-Patrones/`, `Arcos/`, `Cronologia.md`).
  2. Renombrar archivos si el nombre canónico cambió y actualizar todos los enlaces entrantes.
  3. Registrar una nota breve en la crónica o en la sección **Fuentes / Correcciones** para conservar trazabilidad.
  4. No reintroducir el dato antiguo al proponer continuidad.

- **Contradicción implícita:** información nueva del relato o log choca con un dato ya registrado sin que el usuario declare una corrección (ej.: un personaje aparece en una ubicación distinta a la ficha, una fecha incompatible o una pertenencia diferente).
  - No es una corrección: **no asumir** qué valor prevalece, **no sobrescribir** fichas ni elegir entre versiones.
  - Conservar el insumo íntegro en la crónica y frenar la actualización del dato en conflicto en las fichas de `Mundo/`.
  - Exponer el dato existente (valor, fuente y estado epistémico) frente al dato nuevo (valor y fuente) y preguntar al usuario cómo resolver el conflicto antes de modificar fichas (ej.: corregir canon, mantener el dato previo, marcar como `pendiente`/en disputa o registrar como versión/rumor IC).
  - Ver protocolo en [../SKILL.md](../SKILL.md) (Flujo A).
