# Roadmap — MasterLoreHelper

Hoja de ruta inicial del skill **`master-lore-helper`**.

## Principios de Arquitectura

- **Separación estricta:** `MasterLoreHelper` (este repositorio público) define únicamente el comportamiento, contratos y convenciones del skill. El **vault Markdown externo** es el repositorio independiente que actúa como *Source of Truth* del lore.
- **Adaptadores especializados fuera del skill:** el parseo de logs de chat específicos, el análisis visual de imágenes y el procesamiento de video viven en herramientas externas especializadas. Todas entregan resultados livianos e inmutables que respetan el contrato `raw`.
- **Cero pérdida de datos:** todo insumo ingresado (texto directo en chat o archivo seleccionado de una sesión externa) se conserva como `raw` inmutable en estado `a-procesar` antes de extraer entidades o hechos.
- **Cero suposiciones:** si ingresa información contradictoria con el canon existente, el skill se detiene y pregunta mostrando ambas fuentes antes de sobrescribir.
- **Ingesta externa explícita (bajo demanda):** la carpeta externa de sesiones se configura localmente (sin rutas personales en este repo) y solo se lista **a pedido**. El usuario elige manualmente qué archivos entran como `raw`.
- **Privacidad y portabilidad:** nunca se versionan rutas locales, nombres de usuario del sistema operativo, credenciales ni lore privado en `MasterLoreHelper`.

---

## Hitos (Milestones)

### 1. Gobernanza e Integridad del Canon

- Automatizaciones estándar de `dev`:
  - Cierre automático de Issues al integrar en `dev` (`close-issues-on-dev.yml`).
  - Chequeo liviano del repositorio (enlaces Markdown internos y verificación de que no se filtren rutas personales).
- **Épica — Detección de contradicciones y desambiguación:**
  - Diferenciar *corrección explícita* de *contradicción implícita* en `extraction-rules.md` y `SKILL.md`.
  - Protocolo para frenar, exponer el conflicto (dato existente + fuente vs. dato nuevo + fuente) y pedir confirmación antes de actualizar fichas.

### 2. Consultas Fieles y Navegables

- **Épica — Respuestas resumidas con contexto e hilos de investigación:**
  - Ajustar el Flujo B para responder por defecto de forma fiel, completa y **resumida** (la versión íntegra sin resumir solo se entrega a pedido explícito).
  - Incluir un resumen de contexto breve que destaque puntos narrativos adicionales para investigar más allá de la consulta inicial.
  - Mantener citas exactas, estado epistémico y filtro estricto de compartimentación IC/OOC.

### 3. Contrato `raw` e Ingesta Externa

- **Épica — Especificación `raw` inmutable y archivo testigo:**
  - Definir la convención de staging `a-procesar` → `procesado` en el vault (aplicable primero al texto escrito directamente en chat).
  - Definir la resolución local opcional de la carpeta externa de sesiones (análoga a `MASTER_LORE_VAULT`, p. ej. `MASTER_LORE_SESSIONS` o archivo local no versionado).
  - Especificar el listado **bajo demanda** de sesiones/archivos disponibles y la selección manual por el usuario.
  - Especificar el **archivo testigo por sesión** en la carpeta externa, que registra explícitamente **qué archivos fueron tomados como `raw` y cuáles no**, para que consultas futuras sepan con exactitud qué falta.
  - Definir el contrato mínimo (metadatos de origen, tipo de fuente, hash/referencia opcional) para que adaptadores externos (parseo de chat, imágenes, video) entreguen `raw` liviano sin inflar el vault Git con binarios pesados.

### 4. Calibración del Skill

- **Épica — Escenarios de referencia y verificación:**
  - Ampliar `skills/master-lore-helper/examples/` con casos verificables que cubran:
    - Detección de contradicciones y pregunta de desambiguación.
    - Filtro de compartimentación IC/OOC.
    - Consulta resumida con contexto e hilos adicionales vs. expansión completa a pedido.
    - Flujo `raw` inmutable (`a-procesar` → `procesado`) y lectura/actualización del archivo testigo por sesión.
