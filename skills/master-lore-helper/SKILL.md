---
name: master-lore-helper
description: Ingesta, extracción estructurada, consulta con continuidad narrativa y actualización de arcos sobre un vault Markdown de roleplay (cero fricción para el usuario, estados epistémicos estrictos y compartimentación de secretos por facción/personaje).
---

# Master Lore Helper

Skill para gestionar un **vault de lore y roleplay en Markdown** sin obligar al usuario a pensar en plantillas, carpetas ni sintaxis. El usuario cuenta la historia libremente o pega logs de chat; el skill archiva el texto completo, extrae entidades/hechos, enlaza todo y mantiene coherencia entre sesiones.

## 0. Resolución del Vault (Obligatorio al iniciar)

Antes de leer o escribir lore, resolver `<vault>` en este orden:

1. Variable de entorno `MASTER_LORE_VAULT`.
2. Archivo local no versionado: `.master-lore-vault` en el workspace actual o `~/.config/master-lore-helper/vault`.
3. El directorio de trabajo actual, si contiene `INDEX.md` (con estructura de vault).
4. Si ninguno aplica, preguntar al usuario la ruta del vault una sola vez.

**Nunca** guardar rutas personales ni datos narrativos privados dentro del repositorio de tooling `MasterLoreHelper`.

### 0.1 Resolución de Sesiones Externas (Opcional)

La carpeta externa de sesiones (`<sessions>`) es **opcional** y se resuelve de forma análoga a `<vault>`:

1. Variable de entorno `MASTER_LORE_SESSIONS`.
2. Archivo local no versionado: `.master-lore-sessions` en el workspace actual o `~/.config/master-lore-helper/sessions`.
3. Si ninguno aplica, **no es error ni bloquea el uso normal del vault**; solo preguntar la ruta si el usuario pide listar sesiones externas.

Reglas de uso de `<sessions>`:
- **Listado estrictamente bajo demanda:** escanear `<sessions>` únicamente cuando el usuario lo solicite explícitamente; nunca escanear al iniciar ni periódicamente.
- **Selección manual explícita:** antes de ingresar cualquier archivo de `<sessions>` como `raw`, el usuario debe elegir manualmente el archivo; nunca ingerir archivos automáticamente. Ver [references/raw-contract.md](references/raw-contract.md).
- **Testigo por sesión (`raw-witness.md`):** cada sesión puede tener `<sessions>/<sesion>/raw-witness.md` (ver [references/raw-contract.md](references/raw-contract.md)). Se lee **solo al listar o revisar archivos bajo demanda explícita** y únicamente si existe; nunca al iniciar ni por escaneo periódico. Al leerlo, contrastarlo con la carpeta de la sesión y reportar sin mutar el vault: archivos nuevos como `pendiente`, faltantes registrados sin borrar el registro, y modificados (hash distinto) sin asumir re-ingesta ni sobrescribir `Raw/`.
- **Creación y actualización del testigo:** crear o actualizar `<sessions>/<sesion>/raw-witness.md` **solo tras una ingesta confirmada manualmente por el usuario**, registrando los archivos tomados (estado `a-procesar`/`procesado` y destino en el vault) y los no tomados (`pendiente`/`descartado` con motivo opcional). Cualquier dato desconocido se marca `pendiente`; nunca inventar fechas, hashes, sesiones ni motivos. El testigo nunca se ingiere como `raw`.

Antes de modificar archivos en `<vault>`, consultar:
- [references/vault-layout.md](references/vault-layout.md) — estructura de carpetas y fichas mínimas.
- [references/extraction-rules.md](references/extraction-rules.md) — estados epistémicos, compartimentación de secretos y reglas de extracción.
- [references/raw-contract.md](references/raw-contract.md) — metadatos mínimos para insumos `raw` de adaptadores externos.

---

## 1. Flujo A — Ingesta y Extracción Automática

Se activa cuando el usuario cuenta qué pasó en una sesión, dicta lore fundacional, propone una misión/idea o pega logs de chat de rol.

1. **Stage raw inmutable:**
   - Antes de extraer entidades, guardar el texto directo recibido en chat (relato, dictado o log pegado) íntegro y literal en `<vault>/Raw/a-procesar/YYYY-MM-DD-<slug>.md`, sin frontmatter ni ediciones.
   - Los insumos entregados por adaptadores externos (logs de chat, análisis visual, video) siguen el contrato de [references/raw-contract.md](references/raw-contract.md) y mantienen su cuerpo igualmente inmutable.
   - Si el insumo proviene de `<sessions>`: aplicar las reglas del testigo definidas en la sección `0.1` y en [references/raw-contract.md](references/raw-contract.md); al mover el `raw` a `Raw/procesado/`, actualizar `estado` y `destino` de su fila sin borrar el registro.
   - Al finalizar el procesamiento (tras archivar la crónica y actualizar `Mundo/`), **mover** el archivo a `<vault>/Raw/procesado/YYYY-MM-DD-<slug>.md` conservando su contenido original sin alterarlo; nunca editarlo, borrarlo ni sobrescribirlo. Ver [references/vault-layout.md](references/vault-layout.md).
   - Los insumos ya persistidos en el vault (ej. `Cronicas/` o `Ideas.md`) no se duplican en `Raw/`.
2. **Archivar el relato completo (respaldo histórico legible):**
   - Guardar la narrativa o log íntegro en `<vault>/Cronicas/YYYY-MM-DD-<slug>.md` sin recortar diálogos ni detalles.
   - Si el insumo proviene de `<vault>/Ideas.md`, conservar el enlace a esa fuente y actualizarla solo si el usuario pide corregir o promover una idea.
3. **Extraer entidades y hechos (sin inventar datos):**
   - **Personajes:** distinguir `pj-propio`, `pj-externo` (otro jugador) o `npc`. Extraer nombre, alias, rol, facción, ubicación actual, estado vital/narrativo y qué sabe / qué no sabe.
   - **Facciones / Organizaciones:** nombre, tipo (gremio, rama, fachada, cartel), base de operaciones, miembros conocidos y política de secreto/visibilidad.
   - **Locaciones:** nombre, región/zona, sub-áreas, accesos, detalles de entorno y personajes presentes.
   - **Objetos y Patrones:** objetos clave, rituales, notas, pistas o patrones recurrentes.
   - **Relaciones:** vínculos explícitos con enlaces Markdown relativos (`[Nombre](../Personajes/slug.md)`).
   - **Arcos / Misiones:** objetivo, trasfondo, estado (`propuesta`, `en-prueba`, `activo`, `resuelto`, `cancelado`) e implicados.
   - **Cronología:** agregar hitos confirmados a `<vault>/Mundo/Cronologia.md` con enlace a la crónica y/o arco.
4. **Respetar estados epistémicos, correcciones y contradicciones:**
   - Usar exactamente: `aprobado` (canon), `en-prueba`, `propuesta`, `pendiente`.
   - **Corrección explícita:** si el usuario indica que un dato previo es erróneo y da el valor correcto, **actualizar todas las fichas afectadas** y dejar una breve nota en el historial de cambios/correcciones de la entidad o crónica correspondiente.
   - **Contradicción implícita:** si información nueva choca con un dato registrado sin que el usuario declare una corrección (ver [references/extraction-rules.md](references/extraction-rules.md)), **no asumir ni sobrescribir**; aplicar este protocolo antes de modificar fichas:
     1. Conservar el insumo ingresado completo (crónica/archivo) sin descartar nada.
     2. Frenar la actualización del dato en conflicto en las fichas de `Mundo/`.
     3. Exponer con claridad el dato existente (valor, fuente y estado epistémico) frente al dato nuevo (valor y fuente).
     4. Preguntar al usuario cómo resolver el conflicto antes de modificar fichas (ej.: corregir canon, mantener el dato previo, marcar como `pendiente`/en disputa o registrar como versión/rumor IC).
   - **No inventar nunca** valores faltantes; marcarlos explícitamente como `pendiente`.
5. **Actualizar navegación:**
   - Verificar que `<vault>/INDEX.md` enlace las secciones principales (`Cronicas/`, `Mundo/Cronologia.md`, etc.) sin romper enlaces existentes.
6. **Auto-commit y resumen breve al usuario:**
   - Si `<vault>` es un repositorio Git, **commitear automáticamente** los cambios narrativos realizados con un mensaje claro (y no dejar cambios sueltos sin registrar).
   - Informar qué se archivó, qué entidades se crearon/actualizaron, qué secretos quedaron compartimentados y qué datos quedaron `pendiente`.

---

## 2. Flujo B — Consulta y Continuidad Narrativa

Se activa ante preguntas como *"¿dónde está X?"*, *"¿qué sabe Y de Z?"*, *"¿qué pasó con tal arco?"* o *"proponeme cómo seguir"*.

1. **Buscar en `<vault>`** (`Mundo/`, `Cronicas/`, `Ideas.md`, `INDEX.md`).
2. **Aplicar filtro de compartimentación (IC vs. OOC):**
   - Ante *"¿qué sabe Y de Z?"*, responder **únicamente** con datos a los que `Y` tiene acceso real según su facción, presencia en escena o entradas explícitas en `Conocimiento`.
   - Los datos marcados con `visibilidad: faccion:<slug>` o `restringido` **no se atribuyen** a personajes fuera de ese círculo. Si el usuario pregunta en OOC (como director/autor), se aclara quién sabe el secreto y quién no.
   - El filtro aplica a toda la salida: respuesta principal, resumen de contexto e hilos sugeridos.
3. **Respuesta principal por defecto (resumida):**
   - Entregar una respuesta **fiel, completa y resumida**, sin inventar datos; cubrir la información relevante sin alterar hechos.
   - **Detalle íntegro solo a pedido:** entregar la versión completa o sin resumir únicamente cuando el usuario lo solicite explícitamente.
4. **Citar fuentes exactas:**
   - Incluir enlaces Markdown a las notas exactas del vault y aclarar el estado epistémico (`aprobado`, `en-prueba`, `propuesta`, `pendiente`) de cada afirmación relevante.
5. **Resumen de contexto e hilos a investigar:**
   - Añadir un bloque breve de contexto que destaque puntos narrativos relacionados, cabos sueltos o preguntas adicionales relevantes para profundizar más allá de la consulta inicial.
   - Mantener este bloque y los hilos sugeridos dentro de la compartimentación y sin inventar datos.
6. **Proponer continuidad coherente:**
   - Sugerir 2–3 caminos posibles que respeten el canon, los secretos vigentes y las motivaciones reales de cada personaje involucrado, marcándolos como `propuesta`.

---

## 3. Flujo C — Actualización de Arcos y Estado del Mundo

Se activa cuando una misión o arco avanza, cambia de plan o se resuelve en rol.

1. Registrar el relato de resolución en `<vault>/Cronicas/YYYY-MM-DD-<slug>.md`.
2. Actualizar `<vault>/Mundo/Arcos/<arco>.md` (nuevo estado, resumen de resolución y consecuencias).
3. Propagar los cambios a cada entidad afectada:
   - Muerte, captura, huida o cambio de ubicación de personajes.
   - Cambio de facción, alias o estatus (ej.: ex-miembro que pasa a mercenario).
   - **Actualización de conocimiento:** quién aprendió qué nuevo dato o secreto (y quién sigue sin saberlo).
   - Estado de facciones, locaciones u objetos afectados.
4. Añadir el evento a `<vault>/Mundo/Cronologia.md` enlazando la crónica y el arco.
5. Verificar que ningún enlace interno quede roto.
6. Si `<vault>` es un repositorio Git, **commitear automáticamente** los cambios narrativos realizados.
