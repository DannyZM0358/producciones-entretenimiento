# Producciones · Entretenimiento

Herramientas de producción de los shows del Departamento de Entretenimiento (Fiesta Resort & Club Vacacional, Puntarenas). La portada permite elegir el show y desde cada uno «← Producciones» vuelve a ella.

- **ILUSIÓN** (`/ilusion/`): show navideño. Guion v4 completo en formato de libreto, escaleta por actos, dramatis personae, 124 cues con pie de GO y consola de llamado, plan de trabajo, llamados y lista de pistas.
- **La Mezcla Perfecta** (`/la-mezcla-perfecta/`): show de variedades como programa de TV en vivo. Escaleta por bloques, guion, desglose, elenco, cues, plan de trabajo y llamados.

Cada herramienta exporta PDF: guion, escaleta, hoja de cues, desglose, hoja de llamado y, en ILUSIÓN, lista de pistas.

## Estructura

```
fuente/portada.html               portada (elegir show)
fuente/<show>/index.html          copia exacta del artefacto de Claude del show
fuente/<show>/data/show.json      datos del show
construir.py                      arma sitio/ a partir de fuente/
sitio/                            lo que publica Netlify (no se edita a mano)
netlify.toml                      publish = "sitio"
```

## Publicar en Netlify

Netlify › Add new site › Import an existing project › GitHub › este repositorio. Netlify lee `netlify.toml` y publica `sitio/` sin comandos de construcción.

## Cómo guarda los datos

- **Artefacto de Claude:** es la versión de trabajo de cada show. Guarda en el artefacto.
- **Netlify:** cada persona guarda en su propio navegador («Guardado en este navegador»). No se comparte con el equipo ni llega al artefacto. Para mover cambios: «Show › Exportar › Respaldo» e «Importar respaldo».

Si el equipo tiene que editar lo mismo desde Netlify, hace falta una base de datos compartida (por ejemplo, Supabase con usuarios).

## Actualizar un show

1. Copie el `index.html` y el `data/show.json` vigentes del artefacto a `fuente/<show>/`.
2. Ejecute `python3 construir.py`.
3. Pruebe en computadora, iPad y teléfono; luego commit y push. Netlify publica solo.

## Agregar un show nuevo

Copie su artefacto a `fuente/<carpeta>/`, agréguelo a `SHOWS` en `construir.py` y sume su tarjeta en `fuente/portada.html`.

## Artefactos de origen

- ILUSIÓN: https://claude.ai/artifact/NYMp3EM6uWagxZpCqEUKiC
- La Mezcla Perfecta: https://claude.ai/artifact/S9phYQmF3L6cFkPDeuDbaM
