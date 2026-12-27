# AGENTS.md — MasterLoreHelper

Reglas operativas para asistentes de IA y colaboradores dentro de **MasterLoreHelper**.

## 1. Propósito y Frontera

- Este repositorio es **público** y contiene **únicamente** el skill `master-lore-helper` (`skills/master-lore-helper/`), sus referencias, convenciones y ejemplos de calibración.
- El skill se **usa y desarrolla exclusivamente desde este proyecto** (no se enlaza globalmente). Al usarlo, el contenido narrativo se escribe en el vault externo configurado; los cambios de comportamiento del skill se guardan aquí.
- **Nunca** commitear rutas locales personales, nombres de usuario del sistema operativo, credenciales ni archivos de configuración local (`.master-lore-vault`).
- Los datos narrativos reales de una campaña viven en un **vault Markdown externo** configurado mediante `MASTER_LORE_VAULT`, `~/.config/master-lore-helper/vault` o `.master-lore-vault`.

## 2. Principios de Diseño (YAGNI)

- Mantener el skill simple, declarativo y en Markdown legible. No introducir bases de datos, servidores ni scripts externos hasta que exista una necesidad real comprobada.
- Cero fricción para el usuario: cuando se invoca el skill, el usuario habla libremente de la historia; el skill se encarga de archivar, extraer, enlazar y respetar la compartimentación del conocimiento.

## 3. Reglas Narrativas Innegociables del Skill

1. **No inventar nunca** datos faltantes (nombres, ubicaciones, afiliaciones, conocimiento o resoluciones). Usar el estado `pendiente`.
2. **Separar estados epistémicos:** `aprobado` (canon), `en-prueba`, `propuesta`, `pendiente`.
3. **Compartimentación estricta (IC vs. OOC):** Registrar explícitamente la visibilidad de secretos por facción o personaje. Nunca asumir que un personaje conoce un dato secreto solo porque existe en el vault.

## 4. Flujo Git

- `dev` es la rama de integración; `main` solo recibe promociones estables desde `dev`.
- Cambios en `MasterLoreHelper` siguen ramas efímeras desde `dev` y Pull Requests (los cambios de lore en el vault externo **no** usan GitHub Issues).
