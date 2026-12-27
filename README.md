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
        │   └── extraction-rules.md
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

## Flujo de trabajo del repositorio

- `dev`: rama de integración continua para iterar el skill.
- `main`: rama estable con versiones promovidas desde `dev`.
- Todo cambio estructural o de reglas del skill se gestiona mediante ramas efímeras y Pull Requests hacia `dev`.
