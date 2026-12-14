# inbox/: local reference library (never committed)

Drop anything that is **context for the design**: photos, screenshots, datasheet PDFs, sketches, other people's builds.
Everything in this folder except this README is gitignored. **The files stay here on your machine and never go to GitHub.**

What goes into git is the *knowledge* taken from these files, written as text:

| From a… | Claude records… | In |
|---|---|---|
| Measurement photo | the dimension, with `local: inbox/<file>` as evidence | `reference/measurements.md` |
| Datasheet / manual | key specs plus the vendor URL | `reference/datasheets.md`, `requirements/02-gear-inventory.md` |
| Sketch / idea / other build | the requirement or design idea (plus a link if public) | `requirements/`, `modules/<name>/notes.md`, `reference/inspiration/` |

Organise freely, e.g. `inbox/mele-cluster/`, `inbox/power/`. Files may stay here permanently.

Photos meant for the public repo (finished prints, the built rack) are different: those go to `modules/<name>/images/`
or `docs/images/` on purpose. Check them first with `python3 -I tools/check_photo_gps.py <files>`.
