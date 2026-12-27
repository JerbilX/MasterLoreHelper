# Estructura del Vault Destino (`vault-layout.md`)

Convención mínima para cualquier vault Markdown operado por `master-lore-helper`.

## Árbol Base

```text
<vault>/
├── INDEX.md                               # Índice general del vault
├── Ideas.md                               # Bandeja de propuestas previas (no borrar)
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
