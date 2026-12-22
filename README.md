# CampusIA

Portal común de las apps de asignatura con IA hechas con el profesorado de la Universidad Miguel Hernández de Elche (UMH), la Universidad Politécnica Estatal del Carchi (UPEC) y la Universidad Nacional Pedro Henríquez Ureña (UNPHU). Se publica en `https://campusia-hub.github.io/`.

La página reúne:

- **La comparación de portada**: el curso en directo «Del prompt al DOI» (antes) frente a AprendIA (ahora).
- **Las asignaturas con tutor de IA**, los ejemplos de `datos/tutor_ia.json`.
- **AprendIA**, la app para el profesorado que convierte el curso «Del prompt al DOI» ([pdi_ia2027](https://fborrasumh.github.io/pdi_ia2027/)) en retos con un tutor de IA que guía paso a paso, comparada con el curso en directo. Se publica en `https://campusia-hub.github.io/aprendia/`.
- **El catálogo** de apps de asignatura (galería curada), filtrable por universidad.
- **Los portales por titulación** (`campusia-*`) y el catálogo general [Herramientas IA para la academia](https://fborrasumh.github.io/ia/).

Es una iniciativa de innovación docente, no una web oficial de ninguna universidad.

## Actualizar el portal

`index.html` se genera; no se edita a mano.

```bash
cp ../aprendia/asignaturas.json datos/   # el registro vive en campusia-hub/aprendia
python3 herramientas/build_portal.py
```

| Fichero | Contenido |
|---|---|
| `datos/asignaturas.json` | Copia del registro de [campusia-hub/aprendia](https://github.com/campusia-hub/aprendia): una entrada por app (universidad, titulación, asignatura, código, autores con ORCID, DOI, galería) |
| `datos/tutor_ia.json` | Asignaturas con tutor de IA que salen como ejemplo en la portada, por titulación. En `extra`, las que aún no están en el registro |
| `datos/descripciones.json` | Subtítulo de cada app en es/en/pt, tomado del catálogo [fborrasumh/ia](https://github.com/fborrasumh/ia) |
| `herramientas/plantilla.html` | La página, con los textos en español en el HTML y en inglés y portugués en `T` |
| `herramientas/base.css`, `herramientas/clave.html` | El estilo y la sección «La clave de IA», comunes a los portales CampusIA |

El botón «Abrir AprendIA» se activa solo a partir de la fecha de `APRENDIA_DESDE` en la plantilla.

## Licencia

MIT. Véase [LICENSE](LICENSE).
