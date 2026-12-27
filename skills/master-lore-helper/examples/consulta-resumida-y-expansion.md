# Ejemplo de Calibración: Consulta Resumida por Defecto y Expansión a Pedido

> **Propósito en `MasterLoreHelper`:** Escenario sintético y neutro para calibrar el **Flujo B — Consulta y Continuidad Narrativa** de [SKILL.md](../SKILL.md) (pasos 2–6) y la regla de respuesta resumida con expansión solo a pedido de [references/extraction-rules.md](../references/extraction-rules.md) (sección 2). Todos los nombres, lugares y hechos de este ejemplo son inventados para calibración; no representan lore real de ninguna campaña ni contienen rutas personales.

## 1. Canon Sintético de Referencia

- **Hechos públicos (`aprobado`, `visibilidad: publica`):**
  - **Tomás Rueda** es un `npc` arriero de la **Caravana de Cobre**; su estado vital es `vivo`.
  - **Lucía Beltrán** es una `npc` capataz de la **Caravana de Cobre**.
  - La **Caravana de Cobre** llevaba **cuatro mulas** y viajaba de **Vado Seco** a **Puerto Lumen** con **herramientas de cobre** y **sal medicinal**.
  - El **14 de marzo**, al anochecer, la caravana fue emboscada en el **Puente Roto** por los **Salteadores del Páramo**.
  - Se perdió **parte de las herramientas de cobre**; la **sal medicinal** quedó intacta y se conserva en las **dos mulas** que llegaron con **Tomás Rueda**.
  - **Tomás Rueda** sufrió una **herida leve en el brazo izquierdo**.
  - En la crónica, **Tomás Rueda** relató: *"Nos atacaron al cruzar el puente; alcancé a cubrir el brazo y solté una de las cargas"* (`aprobado`; relato registrado).
  - El **15 de marzo**, **Tomás Rueda** llegó con **dos mulas** al **Refugio de la Viga**, en **Paso del Cuervo**, donde se encuentra actualmente.
  - El **Refugio de la Viga** es una posta de arrieros con pozo y cobertizo.
  - El arco **`caravana-de-cobre`** está `activo`; su objetivo es entregar la carga restante en **Puerto Lumen** y sus implicados son **Tomás Rueda**, **Lucía Beltrán** y los **Salteadores del Páramo**.
- **Datos sin confirmar (`pendiente`):**
  - El paradero de **Lucía Beltrán** tras la emboscada.
  - El destino de las **otras dos mulas** de la caravana.
  - Si los **Salteadores del Páramo** permanecen en el **Puente Roto**.
  - Si se recuperarán las **herramientas de cobre** perdidas.
  - La llegada de la caravana o de **Tomás Rueda** a **Puerto Lumen**: no hay crónica que la registre.
- **Dato restringido (solo calibración OOC; excluido de ambas respuestas):**
  - **Lucía Beltrán** entregó en secreto el itinerario de la caravana a los **Salteadores del Páramo** (`aprobado`; `visibilidad: privada:lucia-beltran`).
  - **Tomás Rueda** no conoce ese dato (`aprobado`; lore fundacional).
- **Regla de inferencia cero:** ningún dato fuera de esta sección se agrega a las respuestas; lo no confirmado queda `pendiente` y no se atribuye conocimiento por proximidad.

### Fichas del Vault de Referencia

| Archivo en `<vault>/` | Estado | Visibilidad | Claves de Calibración |
| :--- | :--- | :--- | :--- |
| `Mundo/Arcos/caravana-de-cobre.md` | `aprobado` (arco `activo`) | `publica` | Objetivo de entrega en Puerto Lumen; implicados Tomás Rueda, Lucía Beltrán y Salteadores del Páramo. |
| `Mundo/Personajes/tomas-rueda.md` | `aprobado` | `publica` | `npc` arriero; `vivo`; herida leve en brazo izquierdo; actualmente en Refugio de la Viga. |
| `Mundo/Personajes/lucia-beltran.md` | `aprobado` (perfil) | `publica` (perfil) / `privada:lucia-beltran` (secreto) | `npc` capataz; paradero `pendiente`; secreto fuera de las respuestas. |
| `Mundo/Facciones/salteadores-del-paramo.md` | `aprobado` | `publica` | Atacantes en el Puente Roto el 14 de marzo. |
| `Mundo/Locaciones/puente-roto.md` | `aprobado` | `publica` | Lugar de la emboscada; permanencia de los salteadores `pendiente`. |
| `Mundo/Locaciones/refugio-de-la-viga.md` | `aprobado` | `publica` | Posta de arrieros con pozo y cobertizo, en Paso del Cuervo; ubicación actual de Tomás Rueda. |
| `Mundo/Locaciones/vado-seco.md` | `aprobado` | `publica` | Origen del viaje de la caravana. |
| `Mundo/Locaciones/puerto-lumen.md` | `aprobado` | `publica` | Destino del viaje; llegada no registrada (`pendiente`). |
| `Cronicas/YYYY-MM-DD-emboscada-puente-roto.md` | Insumo archivado | `publica` | Crónica de la emboscada del 14 de marzo y relato de Tomás Rueda. |

## 2. Respuesta por Defecto (Resumida)

- **Pregunta:** *"¿Qué pasó con el arco de la Caravana de Cobre y dónde está Tomás Rueda?"*
- **Modo:** consulta general sin pedido explícito de detalle íntegro; filtro de compartimentación activo (Flujo B, pasos 2–5). No se incluye el dato con `visibilidad: privada:lucia-beltran`.

### 2.1 Respuesta Principal (Resumida)

> **Qué pasó (`aprobado`):** el **14 de marzo**, la **Caravana de Cobre** —que viajaba de **Vado Seco** a **Puerto Lumen** con **herramientas de cobre** y **sal medicinal**— fue emboscada al anochecer en el **Puente Roto** por los **Salteadores del Páramo**. Se perdió **parte de las herramientas de cobre**; la **sal medicinal** quedó intacta y se conserva en las **dos mulas** que llegaron con **Tomás Rueda**. **Tomás Rueda** sufrió una **herida leve en el brazo izquierdo** (fuentes: `Mundo/Arcos/caravana-de-cobre.md`, `Mundo/Locaciones/puente-roto.md`, `Cronicas/YYYY-MM-DD-emboscada-puente-roto.md`; `visibilidad: publica`).
>
> **Arco `caravana-de-cobre` (`aprobado`):** está `activo`; su objetivo es entregar la carga restante en **Puerto Lumen** y sus implicados son **Tomás Rueda**, **Lucía Beltrán** y los **Salteadores del Páramo** (fuente: `Mundo/Arcos/caravana-de-cobre.md`).
>
> **Dónde está Tomás Rueda (`aprobado`):** el **15 de marzo** llegó con **dos mulas** al **Refugio de la Viga**, en **Paso del Cuervo**, donde se encuentra actualmente; su estado vital es `vivo` (fuentes: `Mundo/Personajes/tomas-rueda.md`, `Mundo/Locaciones/refugio-de-la-viga.md`, `Cronicas/YYYY-MM-DD-emboscada-puente-roto.md`).
>
> **Pendiente (`pendiente`):** el paradero de **Lucía Beltrán**, el destino de las **otras dos mulas**, si los **Salteadores del Páramo** permanecen en el **Puente Roto**, si se recuperarán las **herramientas de cobre** perdidas y la llegada de la caravana a **Puerto Lumen** (fuentes: `Mundo/Personajes/lucia-beltran.md`, `Mundo/Arcos/caravana-de-cobre.md`).

### 2.2 Resumen de Contexto e Hilos a Investigar

- **Contexto:** **Tomás Rueda** es un `npc` arriero y **Lucía Beltrán** es la capataz de la **Caravana de Cobre** (`aprobado`; fuentes: `Mundo/Personajes/tomas-rueda.md`, `Mundo/Personajes/lucia-beltran.md`). El arco sigue `activo` y no hay crónica que registre la llegada a **Puerto Lumen** (`aprobado` el estado del arco; `pendiente` la llegada; fuente: `Mundo/Arcos/caravana-de-cobre.md`).
- **Hilo a investigar:** buscar una crónica posterior que confirme la llegada de la caravana a **Puerto Lumen** (`pendiente`; hoy no hay registro).
- **Hilo a investigar:** localizar el paradero de **Lucía Beltrán** y el destino de las **otras dos mulas** (`pendiente`).
- **Hilo a investigar:** confirmar si los **Salteadores del Páramo** permanecen en el **Puente Roto** y si se recuperaron las **herramientas de cobre** perdidas (`pendiente`).

### 2.3 Continuidad Sugerida (`propuesta`)

- `propuesta`: **Tomás Rueda** parte del **Refugio de la Viga** hacia **Puerto Lumen** con las dos mulas y la sal medicinal.
- `propuesta`: **Tomás Rueda** espera en el **Refugio de la Viga** noticias sobre **Lucía Beltrán** y las otras dos mulas.
- `propuesta`: una partida parte hacia el **Puente Roto** para rastrear a los **Salteadores del Páramo** y las mulas restantes.

## 3. Misma Consulta tras Pedido Explícito de Detalle Íntegro

- **Pedido del usuario:** *"Dame el detalle íntegro de lo que pasó con la Caravana de Cobre y de dónde está Tomás Rueda."*
- **Regla aplicada:** se entrega la versión completa o sin resumir únicamente ante pedido explícito (Flujo B, paso 3), manteniendo el filtro de compartimentación y las citas exactas.

### 3.1 Respuesta Principal (Detalle Íntegro)

> **Antecedentes (`aprobado`):** la **Caravana de Cobre** llevaba **cuatro mulas** y viajaba de **Vado Seco** a **Puerto Lumen** con **herramientas de cobre** y **sal medicinal**. **Tomás Rueda** es un `npc` arriero y **Lucía Beltrán** es una `npc` capataz (fuentes: `Mundo/Arcos/caravana-de-cobre.md`, `Mundo/Personajes/tomas-rueda.md`, `Mundo/Personajes/lucia-beltran.md`, `Mundo/Locaciones/vado-seco.md`, `Mundo/Locaciones/puerto-lumen.md`; `visibilidad: publica`).
>
> **La emboscada (`aprobado`):** el **14 de marzo**, al anochecer, la caravana fue emboscada en el **Puente Roto** por los **Salteadores del Páramo**. En la crónica, **Tomás Rueda** relató: *"Nos atacaron al cruzar el puente; alcancé a cubrir el brazo y solté una de las cargas"* (fuentes: `Cronicas/YYYY-MM-DD-emboscada-puente-roto.md`, `Mundo/Locaciones/puente-roto.md`, `Mundo/Facciones/salteadores-del-paramo.md`).
>
> **Consecuencias (`aprobado`):** se perdió **parte de las herramientas de cobre**; la **sal medicinal** quedó intacta y se conserva en las **dos mulas** que llegaron con **Tomás Rueda**. **Tomás Rueda** sufrió una **herida leve en el brazo izquierdo** (fuente: `Cronicas/YYYY-MM-DD-emboscada-puente-roto.md`; `visibilidad: publica`).
>
> **Dónde está Tomás Rueda (`aprobado`):** el **15 de marzo** llegó con **dos mulas** al **Refugio de la Viga**, en **Paso del Cuervo**, una posta de arrieros con pozo y cobertizo; allí se encuentra actualmente y su estado vital es `vivo` (fuentes: `Mundo/Personajes/tomas-rueda.md`, `Mundo/Locaciones/refugio-de-la-viga.md`, `Cronicas/YYYY-MM-DD-emboscada-puente-roto.md`).
>
> **Estado del arco (`aprobado`):** el arco **`caravana-de-cobre`** está `activo`; su objetivo es entregar la carga restante en **Puerto Lumen** y sus implicados son **Tomás Rueda**, **Lucía Beltrán** y los **Salteadores del Páramo** (fuente: `Mundo/Arcos/caravana-de-cobre.md`).
>
> **Datos `pendiente`:** el paradero de **Lucía Beltrán** tras la emboscada; el destino de las **otras dos mulas**; si los **Salteadores del Páramo** permanecen en el **Puente Roto**; si se recuperarán las **herramientas de cobre** perdidas; y la llegada de la caravana o de **Tomás Rueda** a **Puerto Lumen**, que no figura en ninguna crónica (fuentes: `Mundo/Personajes/lucia-beltran.md`, `Mundo/Arcos/caravana-de-cobre.md`, `Mundo/Locaciones/puerto-lumen.md`).

### 3.2 Resumen de Contexto e Hilos a Investigar

- **Contexto:** **Tomás Rueda** permanece en el **Refugio de la Viga** con **dos mulas** y la **sal medicinal** intacta; el **Refugio de la Viga** ofrece pozo y cobertizo (`aprobado`; fuentes: `Mundo/Personajes/tomas-rueda.md`, `Mundo/Locaciones/refugio-de-la-viga.md`). La llegada a **Puerto Lumen** sigue sin crónica que la registre (`pendiente`).
- **Hilo a investigar:** buscar una crónica posterior sobre la llegada de la caravana a **Puerto Lumen** (`pendiente`; hoy no hay registro).
- **Hilo a investigar:** localizar el paradero de **Lucía Beltrán** y el destino de las **otras dos mulas** (`pendiente`).
- **Hilo a investigar:** confirmar si los **Salteadores del Páramo** permanecen en el **Puente Roto** y si se recuperaron las **herramientas de cobre** perdidas (`pendiente`).

### 3.3 Continuidad Sugerida (`propuesta`)

- `propuesta`: **Tomás Rueda** parte del **Refugio de la Viga** hacia **Puerto Lumen** con las dos mulas y la sal medicinal.
- `propuesta`: **Tomás Rueda** espera en el **Refugio de la Viga** noticias sobre **Lucía Beltrán** y las otras dos mulas.
- `propuesta`: una partida parte hacia el **Puente Roto** para rastrear a los **Salteadores del Páramo** y las mulas restantes.

## 4. Nota de Calibración

| Aspecto | Respuesta por defecto (sección 2) | Detalle íntegro (sección 3) |
| :--- | :--- | :--- |
| **Cuándo se entrega** | Siempre, ante la consulta inicial. | Solo tras pedido explícito del usuario. |
| **Nivel de detalle** | Hechos relevantes resumidos con citas y estados epistémicos. | Todos los detalles registrados en el canon: antecedentes, relato de la crónica, consecuencias, estado del arco y pendientes. |
| **Compartimentación** | Omite el dato `visibilidad: privada:lucia-beltran` en respuesta, contexto e hilos. | Mantiene el mismo filtro; ampliar el detalle no autoriza revelar secretos. |
| **Datos no confirmados** | Marca `pendiente` sin inventar. | Idéntico: no agrega hechos fuera de la sección 1. |
| **Continuidad** | 2–3 caminos marcados `propuesta`. | Los mismos caminos coherentes con el canon, también `propuesta`. |

- Todo hecho usado en ambas respuestas proviene estrictamente de la sección 1; ningún detalle se agrega entre secciones.
- Ni la respuesta principal, ni el resumen de contexto, ni los hilos sugeridos de las secciones 2 y 3 mencionan ni insinúan el dato con `visibilidad: privada:lucia-beltran` (la entrega secreta del itinerario por parte de Lucía Beltrán). Si el usuario pidiera explícitamente la verdad OOC del secreto, correspondería la separación **Verdad del mundo (OOC)** vs. **Quién lo sabe (IC)** descrita en [compartimentacion-ic-ooc.md](compartimentacion-ic-ooc.md); este ejemplo mantiene el filtro.
- Las citas usan los archivos exactos del vault listados en la sección 1, con su estado epistémico (`aprobado` o `pendiente`) en cada afirmación relevante.
