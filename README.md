# Producciones · Entretenimiento

Herramientas de producción de los shows del Departamento de Entretenimiento (Fiesta Resort & Club Vacacional, Puntarenas). La portada permite elegir el show y desde cada uno «← Producciones» vuelve a ella.

- **ILUSIÓN** (`/ilusion/`): show navideño. Guion v4 completo en formato de libreto, escaleta por actos, dramatis personae, 124 cues con pie de GO y consola de llamado, plan de trabajo, llamados y lista de pistas.
- **EnFiesta2** (`/enfiesta2/`, antes La Mezcla Perfecta): show de variedades como programa de TV en vivo. Guion v1 con notas de dirección (salen en el guion técnico, no en el de lectura), escaleta por bloques, desglose, elenco, cues, plan de trabajo y llamados. La ruta vieja `/la-mezcla-perfecta/` redirige aquí.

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

- **Sitio de Netlify:** guarda en Supabase (proyecto `producciones-entretenimiento`, tabla `public.shows`, una fila por show). Lo que se edita en un dispositivo aparece en los demás en unos 12 segundos. No hay usuarios: cualquiera con el enlace puede editar. Si dos personas guardan a la vez, entra el primer guardado y a la otra se le carga esa versión.
- **Sin conexión:** los cambios quedan en el navegador y se suben al volver a abrir el show con internet.
- **Historial:** Supabase guarda una copia de la versión anterior cada 10 minutos de edición, por 60 días (`privado.shows_historial`). Ver `supabase/shows.sql`.
- **Artefacto de Claude:** guarda aparte, en el artefacto. No se sincroniza con el sitio. `fuente/<show>/data/show.json` solo es el contenido inicial si la fila aún no existe.

## Actualizar un show

1. Copie el `index.html` y el `data/show.json` vigentes del artefacto a `fuente/<show>/`.
2. Ejecute `python3 construir.py`.
3. Pruebe en computadora, iPad y teléfono; luego commit y push. Netlify publica solo.

## Agregar un show nuevo

Copie su artefacto a `fuente/<carpeta>/`, agréguelo a `SHOWS` en `construir.py` y sume su tarjeta en `fuente/portada.html`.

## Artefactos de origen

- ILUSIÓN: https://claude.ai/artifact/NYMp3EM6uWagxZpCqEUKiC
- EnFiesta2 (antes La Mezcla Perfecta): https://claude.ai/artifact/S9phYQmF3L6cFkPDeuDbaM
