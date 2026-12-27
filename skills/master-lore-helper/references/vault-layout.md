# Estructura del Vault Destino (`vault-layout.md`)

Convención mínima para cualquier vault Markdown operado por `master-lore-helper`.

## Árbol Base

```text
<vault>/
├── INDEX.md                               # Índice general del vault
├── Ideas.md                               # Bandeja de propuestas previas (no borrar)
├── Raw/                                   # Staging de insumos crudos inmutables
│   ├── a-procesar/                        # Insumos crudos pendientes de extracción
│   │   └── YYYY-MM-DD-<slug>.md
│   └── procesado/                         # Insumos crudos ya procesados
│       └── YYYY-MM-DD-<slug>.md
├── Cronicas/                              # Respaldo histórico legible (texto completo / logs)
│   └── YYYY-MM-DD-<slug>.md
└── Mundo/                                 # Estado vivo del canon extraído
    ├── Cronologia.md                      # Línea de tiempo incremental
    ├── Personajes/                        # NPCs, PJs externos y PJs propios
    ├── Facciones/                         # Gremios, ramas, carteles y fachadas
    ├── Locaciones/                        # Regiones, edificios y puntos de interés
    ├── Objetos-y-Patrones/                # Rituales, notas, pistas y objetos clave
    └── Arcos/                             # Misiones y arcos narrativos
```

> Si el vault ya tiene `Plantillas/` (por ejemplo `Plantilla-Personaje.md` con slots de equipamiento para **PJs propios**), respetarla solo para PJs propios. Los **NPCs** y **PJs externos** usan la ficha liviana definida abajo.

## Staging Raw (`Raw/`)

Carpeta de tránsito para insumos crudos (texto directo en chat o entregas de adaptadores externos; ver [raw-contract.md](raw-contract.md)) antes de extraer entidades.

- **Flujo:** todo insumo directo se guarda primero en `Raw/a-procesar/YYYY-MM-DD-<slug>.md`; al terminar el procesamiento se **mueve** a `Raw/procesado/YYYY-MM-DD-<slug>.md`. Los insumos ya persistidos en el vault (ej. `Cronicas/` o `Ideas.md`) no se duplican en `Raw/`.
- **Naming:** el mismo que la crónica (`YYYY-MM-DD-<slug>.md`, `kebab-case` ASCII sin tildes ni espacios). Si un nombre ya existe en el destino, desambiguar con sufijo `-2`, `-3`, etc.
- **Inmutabilidad:** el cuerpo del archivo crudo conserva el texto original íntegro y literal, sin ediciones, resúmenes ni recortes. El texto directo en chat se guarda sin frontmatter; los insumos de adaptadores externos usan el frontmatter mínimo de [raw-contract.md](raw-contract.md). Solo se permite moverlo entre `a-procesar/` y `procesado/`; correcciones y ampliaciones se registran en `Cronicas/` y `Mundo/`, nunca en `Raw/`. No borrar ni sobrescribir archivos crudos.

## Naming

- Nombres de archivo en `kebab-case` ASCII sin tildes ni espacios (ej.: `teleri-darethran.md`, `sentinel-black-candle.md`, `asalto-fort-arand.md`).
- Usar **siempre** enlaces Markdown estándar con rutas relativas (`[Teleri Darethran](../Personajes/teleri-darethran.md)`) para compatibilidad con Obsidian y GitHub.

## Frontmatter Mínimo por Tipo

### Crónica (`Cronicas/YYYY-MM-DD-<slug>.md`)
```yaml
---
tipo: cronica
fecha: YYYY-MM-DD
estado: aprobado # aprobado | en-prueba | propuesta | pendiente
visibilidad: publica # publica | restringida
arcos: []
tags: [cronica]
---
```

### Personaje liviano (`Mundo/Personajes/<slug>.md`)
Aplica a `npc` y `pj-externo` (otro jugador). Para `pj-propio`, usar la plantilla del vault si existe.
```yaml
---
tipo: personaje
categoria: npc # pj-propio | pj-externo | npc
estado: aprobado
nombre: ""
alias: []
raza: ""
genero: ""
facciones: []
ubicacion: ""
estado_vital: vivo # vivo | muerto | desaparecido | desconocido | pendiente
visibilidad: publica # publica | faccion:<slug> | privada:<lista>
tags: [personaje]
---
```
Secciones recomendadas:
- **Identidad y Rol**
- **Motivaciones y Rasgos**
- **Ubicación y Estado Actual**
- **Relaciones** (enlaces)
- **Conocimiento (IC)** — *Qué sabe* / *Qué NO sabe* (explicitando secretos compartimentados)
- **Pendiente de confirmar**
- **Fuentes**

### Facción (`Mundo/Facciones/<slug>.md`)
```yaml
---
tipo: faccion
estado: aprobado
nombre: ""
facción_padre: ""
base: ""
visibilidad: publica # publica | faccion:<slug>
tags: [faccion]
---
```
Secciones recomendadas: **Identidad y Base**, **Estructura / Fachadas**, **Miembros conocidos**, **Reglas de secreto / Visibilidad**, **Relaciones**, **Fuentes**.

### Locación (`Mundo/Locaciones/<slug>.md`)
```yaml
---
tipo: locacion
estado: aprobado
nombre: ""
region: ""
tipo_lugar: ""
visibilidad: publica
tags: [locacion]
---
```
Secciones recomendadas: **Descripción y Entorno**, **Accesos y Detalles Tácticos/Narrativos**, **Personajes y Facciones Presentes**, **Arcos Asociados**, **Pendiente de confirmar**, **Fuentes**.

### Objeto o Patrón (`Mundo/Objetos-y-Patrones/<slug>.md`)
```yaml
---
tipo: objeto-patron
subtipo: patron # objeto | ritual | nota | patron
estado: aprobado
nombre: ""
visibilidad: publica # publica | faccion:<slug>
tags: [objeto-patron]
---
```

### Arco / Misión (`Mundo/Arcos/<slug>.md`)
```yaml
---
tipo: arco
estado: propuesta # propuesta | en-prueba | activo | resuelto | cancelado
visibilidad: publica
facciones: []
locaciones: []
implicados: []
tags: [arco]
---
```
Secciones recomendadas: **Premisa y Objetivo**, **Trasfondo**, **Desarrollo / Giros**, **Estado Actual y Consecuencias**, **Pendiente**, **Fuentes**.
