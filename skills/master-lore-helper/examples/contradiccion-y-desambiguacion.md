# Ejemplo de Calibración: Corrección Explícita vs. Contradicción Implícita

> **Propósito en `MasterLoreHelper`:** Escenario sintético y neutro para calibrar el flujo de **correcciones explícitas** y **contradicciones implícitas** definido en [SKILL.md](../SKILL.md) (Flujo A, paso 4) y en [references/extraction-rules.md](../references/extraction-rules.md) (sección 4). Todos los nombres, lugares y hechos de este ejemplo son inventados para calibración; no representan lore real de ninguna campaña.

## 1. Canon Inicial de Referencia (Sintético)

- **Lore fundacional (`aprobado`):**
  - **Maren Solís** es una `npc` cartógrafa, miembro del **Gremio de Cartógrafos**.
  - Su ubicación registrada es **Puerto Alba**.
  - El **Gremio de Cartógrafos** tiene su sede conocida en **Puerto Alba**; su archivo interno de rutas secretas tiene visibilidad `faccion:gremio-de-cartografos`.
  - **Maren Solís** no conoce el archivo interno de rutas secretas fuera de lo que el gremio le haya compartido explícitamente; no se asume conocimiento por pertenecer al gremio.

## 2. Camino A — Corrección Explícita

### Insumo del usuario

> "Corregí un error mío: el nombre real es **Maren Vall**, no *Maren Solís*. Además, no está en Puerto Alba sino en la **Torre de la Bruma** desde la sesión pasada. Lo anterior quedó mal anotado."

El usuario declara explícitamente que un dato previo es erróneo y entrega el valor correcto. Aplica el camino de **corrección explícita** de [references/extraction-rules.md](../references/extraction-rules.md):

1. Actualizar el dato como `aprobado` en **todas** las fichas y crónicas afectadas (`Personajes/`, `Facciones/`, `Locaciones/`, `Arcos/`, `Cronologia.md`).
2. Renombrar `Mundo/Personajes/maren-solis.md` a `Mundo/Personajes/maren-vall.md` y actualizar todos los enlaces entrantes.
3. Registrar una nota breve en **Fuentes / Correcciones** de la ficha y en la crónica asociada (por ejemplo: *"Nombre corregido de Maren Solís a Maren Vall; ubicación corregida de Puerto Alba a Torre de la Bruma por indicación explícita del usuario."*).
4. No conservar *Maren Solís* como alias ni reintroducirlo al proponer continuidad, porque el usuario lo declaró un error, no una identidad alternativa.
5. No inventar valores faltantes: si el insumo no aclara desde qué fecha exacta está en la Torre de la Bruma, ese detalle queda `pendiente`.

### Resultado Esperado de Extracción

| Archivo en `<vault>/Mundo/` | Cambio aplicado | Estado | Claves de Calibración |
| :--- | :--- | :--- | :--- |
| `Personajes/maren-vall.md` (antes `maren-solis.md`) | Archivo renombrado; `nombre: Maren Vall`; `ubicacion: Torre de la Bruma` | `aprobado` | Enlaces entrantes actualizados; nota en **Fuentes / Correcciones**; sin alias para el nombre erróneo. |
| `Locaciones/torre-de-la-bruma.md` | Vínculo con **Maren Vall** | `aprobado` | Se agrega solo lo confirmado; detalles no mencionados quedan `pendiente`. |
| `Locaciones/puerto-alba.md` | Se retira a **Maren Vall** como presencia actual | `aprobado` | No se borra la locación ni su historia previa. |
| `Facciones/gremio-de-cartografos.md` | Enlace actualizado a **Maren Vall** | `aprobado` | La pertenencia al gremio no cambia; no se altera la visibilidad del archivo secreto. |
| `Cronologia.md` | Entrada con la corrección explícita y enlace a la crónica | `aprobado` | Trazabilidad de la corrección sin reintroducir el dato erróneo como vigente. |

## 3. Camino B — Contradicción Implícita

### Insumo del usuario

> "En la sesión de ayer, Maren Vall apareció discutiendo en la posada de Puerto Alba con un mensajero y después se fue hacia el muelle."

El relato nuevo choca con el dato registrado (`ubicacion: Torre de la Bruma`) sin que el usuario declare una corrección. También podría pasar con una fecha incompatible o una pertenencia distinta. **No es una corrección:** no se asume qué versión prevalece y no se sobrescriben fichas.

### Protocolo Aplicado

1. **Conservar el insumo íntegro:** guardar el texto completo y literal en `Raw/a-procesar/YYYY-MM-DD-<slug>.md` y archivar la crónica en `Cronicas/YYYY-MM-DD-<slug>.md` sin descartar ni recortar nada.
2. **Frenar la actualización del dato en conflicto:** no modificar `ubicacion` en `Mundo/Personajes/maren-vall.md` ni inventar un viaje entre la Torre de la Bruma y Puerto Alba.
3. **Exponer el conflicto con claridad** (valor, fuente y estado epistémico de cada versión) antes de tocar fichas.
4. **Preguntar al usuario cómo resolverlo** y esperar su decisión.

### Presentación del Conflicto

| Versión | Valor | Fuente | Estado epistémico |
| :--- | :--- | :--- | :--- |
| Existente | **Maren Vall** está en **Torre de la Bruma** | Corrección explícita previa registrada en la ficha | `aprobado` |
| Nueva | **Maren Vall** fue vista en la **posada de Puerto Alba** y luego hacia el **muelle** | Relato nuevo de la sesión | Insumo en crónica; sin clasificar en `Mundo/` mientras dure el conflicto |

**Pregunta sugerida al usuario (sin elegir por él):**

> "El relato nuevo ubica a Maren Vall en Puerto Alba, pero su ficha dice que está en la Torre de la Bruma. ¿Cómo lo resolvemos? Opciones: (a) corregir el canon y actualizar la ficha a Puerto Alba; (b) mantener la ubicación previa y registrar el relato como otro momento, rumor o versión IC; (c) marcar la ubicación como `pendiente`/en disputa hasta confirmar; (d) otra decisión."

### Resultado Esperado Mientras el Conflicto Esté Abierto

| Archivo | Estado durante el conflicto | Claves de Calibración |
| :--- | :--- | :--- |
| `Raw/a-procesar/YYYY-MM-DD-<slug>.md` | Insumo literal conservado | Inmutable; no se edita para "arreglar" la contradicción. |
| `Cronicas/YYYY-MM-DD-<slug>.md` | Crónica íntegra archivada | Refleja el relato nuevo tal como se recibió. |
| `Personajes/maren-vall.md` | `ubicacion` sin modificar (`Torre de la Bruma`) | No se sobrescribe ni se elige versión sin respuesta del usuario. |
| `Cronologia.md` | Entrada `pendiente` o sin hito de ubicación resuelto | No fijar como canon un dato en conflicto. |
| `Locaciones/puerto-alba.md` | Sin cambio de presencia confirmada | No inventar traslados, fechas ni causas. |

### Resolución Posterior (Ilustrativa, según decisión del Usuario)

- Si el usuario elige **(a) corregir canon**, se aplica el flujo de corrección explícita: actualizar ficha y enlaces como `aprobado` y dejar nota en **Fuentes / Correcciones**.
- Si elige **(b) mantener el dato previo**, la ficha conserva `Torre de la Bruma` y el relato queda registrado en la crónica como versión/rumor IC, sin alterar el canon.
- Si elige **(c) marcar en disputa**, el campo correspondiente pasa a `pendiente` (o nota de disputa) con referencia a ambas fuentes.
- Si elige **(d) otra decisión**, se registra únicamente lo que el usuario indique, sin inventar datos.

## 4. Regla Común a Ambos Caminos

En ningún camino se inventan valores faltantes: lo no confirmado queda `pendiente`. La diferencia clave es que la corrección explícita **autoriza** actualizar el canon, mientras que la contradicción implícita **obliga a preguntar** antes de modificar las fichas de `Mundo/`.
