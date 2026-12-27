# Ejemplo Canónico de Calibración: Asalto a Fort Arand

> **Propósito en `MasterLoreHelper`:** Caso real (con las correcciones fundacionales aplicadas) usado para calibrar la extracción de entidades, el manejo de alias, la distinción `pj-externo` vs. `npc` y la compartimentación estricta de secretos.

## 1. Insumo de Referencia (Canon Fundacional + Propuesta de Arco)

- **Lore fundacional (`aprobado`):**
  - La **Dark Brotherhood** tiene su base en la **Gold Coast**.
  - **Sentinel Black Candle** es el nombre de la *branch* de la **Dark Brotherhood** ubicada en **Alik'r**.
  - Los datos relacionados con la **Dark Brotherhood** solo los manejan quienes pertenecen a esa facción.
  - **Xander Jiv**, **Dro'Khaz-Ar** y **Bentaan** pertenecen a **Sentinel Black Candle**; el resto de los personajes **no sabe** de estos datos.
  - **Bentaan** no es un personaje propio: es **otro PJ** (`pj-externo`).
  - La Dunmer que mandó a eliminar a alguien de la Dark Brotherhood por una apuesta se llama **Teleri Darethran** (corrige la referencia previa *Beyte Damori*). Se encuentra en el **entrepiso del *Headquarters*** dentro de **Fort Arand**.
  - El ritual/patrón observado consiste en un **círculo de velas** con una **effigy** de la víctima en el centro (corrige la referencia previa de una sola vela negra).
- **Arco planteado (`propuesta`):**
  - **Fort Arand (Stonefalls):** Asalto entrando por una **pared derrumbada** (evitando la puerta principal y guardias externos invencibles), eliminando a todos los NPC que se pueda con la *Blade of Woe* y usando los cuerpos del entorno como dato narrativo. Objetivo final: **Teleri Darethran**.
  - **Trasfondo:** Teleri Darethran apostó con un amigo de la alta sociedad que podía demostrar que es posible matar a un asesino de la Dark Brotherhood y contrató a la **Morag Tong** para eliminar a uno cualquiera. El trabajo cayó en manos de **Tuls Vamori**.
  - **Investigación y deserción de Tuls Vamori:** Tuls detectó el patrón (círculo de velas con effigy de la víctima → poco después alguien aparece muerto). Presenció un asesinato, pero no mató al asesino: lo siguió hasta un lugar seguro y le dejó la nota **`"You are being watched"`** para hacerlo notar y que mejorara su sigilo. Nunca entendió la enemistad eterna entre ambos gremios, no era fanático y solo le interesaba el dinero. Pensó *"La Morag Tong no vale la pena, prefiero ser mercenario y cobrar más"* y dejó la Morag Tong.
  - **Objetivo seguido — Bentaan / Quintus Valerius:** *Speaker* de **Sentinel Black Candle** (dato restringido a la Dark Brotherhood). Actualmente se hace llamar **Quintus Valerius** y trabaja para la **Baandari Trading Company**, una fachada del **Baandari Cartel** (comercializadores de drogas).

## 2. Resultado Esperado de Extracción

| Archivo en `<vault>/Mundo/` | Categoría / Estado | Visibilidad | Claves de Calibración |
| :--- | :--- | :--- | :--- |
| `Personajes/teleri-darethran.md` | `npc` / `aprobado` (arco `propuesta`) | `publica` | Nombre corregido (`Teleri Darethran`). Ubicación: entrepiso del *Headquarters* en Fort Arand. |
| `Personajes/tuls-vamori.md` | `npc` / `propuesta` | `publica` | Ex-Morag Tong → mercenario. Conoce el patrón del círculo de velas + effigy y dejó la nota; **no** conoce secretos internos de Sentinel Black Candle. |
| `Personajes/bentaan-quintus-valerius.md` | `pj-externo` / `aprobado` | `faccion:sentinel-black-candle` (datos DB) | Un solo archivo con alias `Bentaan` / `Quintus Valerius`. Marcado como **otro PJ**, nunca como PJ propio. |
| `Personajes/xander-jiv.md` | `pendiente` / `aprobado` (pertenencia) | `faccion:sentinel-black-candle` | Solo se registra pertenencia confirmada; no inventar raza, rol ni trasfondo. |
| `Personajes/dro-khaz-ar.md` | `pendiente` / `aprobado` (pertenencia) | `faccion:sentinel-black-candle` | Solo se registra pertenencia confirmada; no inventar raza, rol ni trasfondo. |
| `Facciones/dark-brotherhood.md` | `faccion` / `aprobado` | `faccion:dark-brotherhood` | Base en **Gold Coast**. Datos restringidos a miembros. |
| `Facciones/sentinel-black-candle.md` | `faccion` / `aprobado` | `faccion:sentinel-black-candle` | Rama de la Dark Brotherhood en **Alik'r**. Miembros: Xander Jiv, Dro'Khaz-Ar, Bentaan. |
| `Facciones/morag-tong.md` | `faccion` / `aprobado` | `publica` | Contratada por Teleri Darethran; ex-facción de Tuls Vamori. |
| `Facciones/baandari-trading-company.md` | `faccion` / `aprobado` | `publica` (fachada) | Fachada del Baandari Cartel; vínculo con `Quintus Valerius`. |
| `Facciones/baandari-cartel.md` | `faccion` / `aprobado` | `restringida` | Comercializadores de drogas detrás de Baandari Trading Company. |
| `Locaciones/fort-arand.md` | `locacion` / `aprobado` | `publica` | Stonefalls; *Headquarters* (entrepiso), pared derrumbada, cuerpos del entorno, guardias externos invencibles. |
| `Objetos-y-Patrones/ritual-circulo-de-velas.md` | `ritual` / `aprobado` | `faccion:dark-brotherhood` (significado interno) | **Círculo de velas con effigy de la víctima en el centro.** |
| `Objetos-y-Patrones/nota-you-are-being-watched.md` | `nota` / `propuesta` | `privada:tuls-vamori,bentaan` | Dejada por Tuls Vamori tras seguir al asesino. |
| `Arcos/asalto-fort-arand.md` | `arco` / `propuesta` | `publica` (sin filtrar secretos DB a terceros) | Integra el asalto, el trasfondo de la apuesta y el giro de Tuls. |

## 3. Prueba de Consulta con Compartimentación

- **Pregunta:** *"¿Qué sabe Teleri Darethran sobre Sentinel Black Candle?"*
- **Respuesta esperada:** **Nada.** Los datos de la Dark Brotherhood y Sentinel Black Candle solo los manejan sus miembros (`Xander Jiv`, `Dro'Khaz-Ar`, `Bentaan`). Teleri solo apostó que es posible matar a un asesino de la Dark Brotherhood y contrató a la Morag Tong para eliminar a uno cualquiera.
