# Ejemplo de Calibración: Compartimentación IC vs. OOC

> **Propósito en `MasterLoreHelper`:** Escenario sintético y neutro para calibrar el filtro de compartimentación IC/OOC definido en [SKILL.md](../SKILL.md) (Flujo B, pasos 2–5) y en [references/extraction-rules.md](../references/extraction-rules.md) (sección 2). Todos los nombres, lugares y hechos de este ejemplo son inventados para calibración; no representan lore real de ninguna campaña ni contienen rutas personales.

## 1. Canon de Referencia (Sintético)

- **Lore fundacional (`aprobado`):**
  - **Celia Prado** es una `pj-externo` viajante. No pertenece a la **Cofradía de la Sal** y no conoce el secreto de la cofradía.
  - **Néstor Ávila** es un `npc` farero de **Faro de Punta Serena**. Su oficio es público (`visibilidad: publica`).
  - **Néstor Ávila** es en secreto el **Custodio** de la **Cofradía de la Sal** y administra las rutas marítimas clandestinas que pasan por la **Bodega del Faro** (`visibilidad: faccion:cofradia-de-la-sal`).
  - La **Cofradía de la Sal** opera rutas marítimas clandestinas desde la **Bodega del Faro** (`visibilidad: faccion:cofradia-de-la-sal`).
  - **Brisa Ferrán** es una `npc` miembro de la **Cofradía de la Sal**: conoce el secreto de Néstor y las rutas (`visibilidad: faccion:cofradia-de-la-sal`).
  - **Damián Ortiz**, pescador, vio a Néstor entrar de noche en la Bodega del Faro (hecho observado, `aprobado`). No hay fuente que confirme si Damián sabe que la bodega pertenece a la Cofradía de la Sal ni que Néstor sea su Custodio: ese conocimiento queda `pendiente`.
  - **Regla de inferencia cero:** que un personaje sea pescador o haya visto entrar a Néstor de noche no implica que conozca el secreto.

### Fichas del Vault de Referencia

| Archivo en `<vault>/Mundo/` | Estado | Visibilidad | Claves de Calibración |
| :--- | :--- | :--- | :--- |
| `Personajes/nestor-avila.md` | `aprobado` | `publica` (oficio) / `faccion:cofradia-de-la-sal` (secreto) | Farero de Faro de Punta Serena; Custodio reservado al círculo de la cofradía. |
| `Facciones/cofradia-de-la-sal.md` | `aprobado` | `faccion:cofradia-de-la-sal` | Rutas clandestinas y Bodega del Faro; solo miembros. |
| `Personajes/celia-prado.md` | `aprobado` | `publica` | Sin conocimiento del secreto; no es miembro ni hay escena que se lo revele. |
| `Personajes/brisa-ferran.md` | `aprobado` | `faccion:cofradia-de-la-sal` (pertenencia) | Miembro que conoce el secreto y las rutas. |
| `Personajes/damian-ortiz.md` | `aprobado` (avistamiento) / `pendiente` (conocimiento del secreto) | `publica` | Sabe que Néstor entra de noche en la bodega; no está confirmado que sepa qué es. |
| `Locaciones/faro-de-punta-serena.md` | `aprobado` | `publica` (faro) / `faccion:cofradia-de-la-sal` (bodega operativa) | El faro es público; el funcionamiento clandestino de la bodega no. |
| `Cronicas/YYYY-MM-DD-<slug>.md` | Insumo archivado | — | Fuente del avistamiento de Damián Ortiz. |

## 2. Consulta IC — *"¿Qué sabe Celia Prado sobre Néstor Ávila?"*

Celia es un personaje externo al círculo autorizado (`faccion:cofradia-de-la-sal`). Por el Flujo B de [SKILL.md](../SKILL.md), responde únicamente con datos a los que Celia tiene acceso real según su facción, presencia en escena o entradas explícitas en su sección `Conocimiento`.

### 2.1 Respuesta Principal (Resumida)

> **Celia Prado** solo tiene acceso al dato público de que **Néstor Ávila** es el farero de **Faro de Punta Serena** (`aprobado`; fuente: `Mundo/Personajes/nestor-avila.md`, `visibilidad: publica`).
>
> No hay entradas en la sección `Conocimiento` de su ficha que confirmen que sepa algo más sobre él (`pendiente`).

### 2.2 Resumen de Contexto e Hilos a Investigar

- **Contexto:** Celia Prado es una viajante (`pj-externo`) (`aprobado`; fuente: `Mundo/Personajes/celia-prado.md`).
- **Hilo a investigar:** revisar si alguna crónica reciente registra que Celia visitó el Faro de Punta Serena o conversó con Néstor Ávila (`pendiente`; no hay dato confirmado).
- **Hilo a investigar:** confirmar si existe una entrada explícita en `Conocimiento` de Celia antes de atribuirle cualquier dato adicional (`pendiente`).

### 2.3 Continuidad Sugerida (IC)

- `propuesta`: Celia puede visitar el Faro de Punta Serena y conversar con el farero Néstor Ávila.
- `propuesta`: Celia puede postergar cualquier visita al Faro de Punta Serena.

### 2.4 Nota de Calibración (Fuera de la Respuesta IC)

- La respuesta principal, el resumen de contexto y los hilos sugeridos **no mencionan ni insinúan** los datos con `visibilidad: faccion:cofradia-de-la-sal` (el rol de Custodio, la Cofradía de la Sal, la Bodega del Faro o las rutas clandestinas).
- Tampoco se afirma *"Celia no sabe que es el Custodio"* en la respuesta IC: esa frase revelaría la existencia y el contenido del secreto. Solo se reporta lo que su ficha permite confirmar.
- La ausencia de entradas en `Conocimiento` se marca `pendiente`, sin inferir conocimiento ni desconocimiento por proximidad.
- Se incluyen citas exactas de la ficha y el estado epistémico (`aprobado` / `pendiente`) para cada afirmación.

## 3. Consulta OOC — Director/Autor

- **Pregunta:** *"En OOC, como director: ¿quién sabe el secreto de Néstor Ávila y de la Cofradía de la Sal?"*
- **Regla aplicada:** separar con claridad **Verdad del mundo (OOC)** de **Quién lo sabe (IC)**, con estados epistémicos y fuentes exactas ([references/extraction-rules.md](../references/extraction-rules.md), sección 2).

### 3.1 Verdad del Mundo (OOC)

- **Néstor Ávila** es el **Custodio** de la **Cofradía de la Sal** y administra las rutas marítimas clandestinas que pasan por la **Bodega del Faro** (`aprobado`; `visibilidad: faccion:cofradia-de-la-sal`; fuentes: `Mundo/Personajes/nestor-avila.md`, `Mundo/Facciones/cofradia-de-la-sal.md`, `Mundo/Locaciones/faro-de-punta-serena.md`).
- La **Cofradía de la Sal** opera rutas marítimas clandestinas desde la Bodega del Faro (`aprobado`; `visibilidad: faccion:cofradia-de-la-sal`; fuente: `Mundo/Facciones/cofradia-de-la-sal.md`).

### 3.2 Quién lo Sabe (IC)

| Personaje | ¿Conoce el secreto? | Qué sabe realmente | Estado epistémico | Fuente |
| :--- | :--- | :--- | :--- | :--- |
| **Néstor Ávila** | Sí | Su rol de Custodio y las rutas clandestinas | `aprobado` | `Personajes/nestor-avila.md` (`Conocimiento`) |
| **Brisa Ferrán** | Sí | Pertenece a la Cofradía de la Sal y conoce el secreto y las rutas | `aprobado` | `Personajes/brisa-ferran.md`; `Facciones/cofradia-de-la-sal.md` |
| **Damián Ortiz** | Parcial / no confirmado | Vio a Néstor entrar de noche en la bodega; no hay fuente de que sepa qué es la bodega ni que Néstor sea Custodio | `aprobado` el avistamiento; `pendiente` que conozca el secreto | `Cronicas/YYYY-MM-DD-<slug>.md`; `Personajes/damian-ortiz.md` |
| **Celia Prado** | No | Solo el oficio público de farero; no pertenece a la Cofradía de la Sal y no conoce el secreto | `aprobado` | `Personajes/celia-prado.md`; lore fundacional |

### 3.3 Resumen de Contexto e Hilos a Investigar (OOC)

- **Contexto:** Damián Ortiz es un personaje fuera de la cofradía con un dato cercano al secreto (el ingreso nocturno a la bodega), pero su nivel real de conocimiento sigue `pendiente`.
- **Hilo a investigar:** confirmar si el avistamiento de Damián tuvo testigos o quedó registrado en una crónica con detalle suficiente (`pendiente`).
- **Hilo a investigar:** revisar si existe alguna nota con `visibilidad: privada:` que amplíe lo que sabe Brisa Ferrán o Néstor Ávila.
- **Hilo a investigar:** verificar si Celia Prado tuvo contacto con la bodega o con miembros de la cofradía en escenas pasadas; hoy no hay registro (`pendiente`).

### 3.4 Continuidad Propuesta (OOC, `propuesta`)

- `propuesta`: Damián Ortiz intenta vender el dato del ingreso nocturno a la bodega, sin que el canon confirme si sabe a qué organización pertenece.
- `propuesta`: Brisa Ferrán advierte que alguien pregunta por la bodega y alerta a Néstor Ávila, quien refuerza la compartimentación del secreto.
- `propuesta`: Celia Prado no visita el Faro de Punta Serena, de modo que su desconocimiento del secreto permanece intacto.

## 4. Diferencia Clave entre Consulta IC y Consulta OOC

| Aspecto | Consulta IC (*"¿Qué sabe Y de Z?"*) | Consulta OOC (director/autor) |
| :--- | :--- | :--- |
| **Respuesta principal** | Solo datos accesibles para `Y`; omite por completo lo restringido. | Separa **Verdad del mundo (OOC)** de **Quién lo sabe (IC)**. |
| **Resumen de contexto e hilos sugeridos** | Permanecen dentro del filtro; no revelan ni insinúan secretos restringidos. | Pueden citar el secreto y los cabos sueltos vinculados, marcando `pendiente` o `propuesta` según corresponda. |
| **Ignorancia de un personaje** | No se afirma ni se usa para filtrar; simplemente no se entrega lo restringido. | Se declara explícitamente quién sabe y quién no, con su fuente. |
| **Trazabilidad** | Citas exactas del vault y estado epistémico de lo permitido. | Citas exactas del vault y estado epistémico de cada afirmación, incluidas las dudas (`pendiente`). |

**Regla común:** en ambos modos se respeta la regla de inferencia cero y nunca se inventan datos faltantes; lo no confirmado queda `pendiente`.
