# MasterLoreHelper

Repositorio de *tooling* narrativo que aloja el skill **`master-lore-helper`** (`skills/master-lore-helper/`).

## Separación de responsabilidades

- **`MasterLoreHelper` (este repositorio):** Contiene únicamente el skill, sus convenciones de extracción/búsqueda, referencias y ejemplos de calibración. **No** es el repositorio de datos narrativos privados.
- **Vault externo de RP (Markdown en texto plano):** Contiene las crónicas, personajes, facciones, locaciones, arcos y cronología. Allí no se requiere flujo de GitHub Issues para el lore.

## Estructura

```text
MasterLoreHelper/
├── README.md
├── AGENTS.md
├── .gitignore
└── skills/
    └── master-lore-helper/
        ├── SKILL.md
        ├── references/
        │   ├── vault-layout.md
        │   ├── extraction-rules.md
        │   └── raw-contract.md
        └── examples/
            └── fort-arand-canon.md
```

## Conexión con un Vault

El skill resuelve la ruta del vault destino en este orden:

1. Variable de entorno `MASTER_LORE_VAULT`.
2. Archivo local **no versionado**: `.master-lore-vault` en el workspace actual o `~/.config/master-lore-helper/vault`.
3. El directorio de trabajo actual, si ya contiene `INDEX.md` y estructura de vault.
4. Si ninguno aplica, el skill pregunta la ruta una sola vez.

Ejemplo rápido (en tu máquina, sin commitear rutas personales):

```bash
mkdir -p ~/.config/master-lore-helper
echo "/ruta/a/tu/vault-de-rp" > ~/.config/master-lore-helper/vault
```

## Conexión con una carpeta externa de sesiones (opcional)

El skill puede resolver una carpeta externa de sesiones (`<sessions>`) de forma opcional, sin bloquear el uso normal del vault:

1. Variable de entorno `MASTER_LORE_SESSIONS`.
2. Archivo local **no versionado**: `.master-lore-sessions` en el workspace actual o `~/.config/master-lore-helper/sessions`.
3. Si ninguno aplica, solo se pregunta la ruta cuando el usuario pide listar sesiones externas.

El listado es **estrictamente bajo demanda** y la ingesta de cualquier archivo como `raw` requiere **selección manual explícita** del usuario.

Ejemplo rápido (sin commitear rutas personales):

```bash
export MASTER_LORE_SESSIONS="/ruta/a/tu/carpeta-de-sesiones"
# o bien:
echo "/ruta/a/tu/carpeta-de-sesiones" > ~/.config/master-lore-helper/sessions
```

## Flujo de trabajo del repositorio

- `dev`: rama de integración continua para iterar el skill.
- `main`: rama estable con versiones promovidas desde `dev`.
- Todo cambio estructural o de reglas del skill se gestiona mediante ramas efímeras y Pull Requests hacia `dev`.
