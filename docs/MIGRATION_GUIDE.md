# Guía de migración desde el prototipo

## Objetivo

La versión anterior queda como registro del primer avance. La nueva organización se entrega como una línea separada para que se pueda revisar sin reemplazar el prototipo publicado.

## Correspondencia de archivos

| Prototipo | Versión modular 2.0 |
|---|---|
| `app.py` (todo en uno) | `app.py` + `fusion_lab/ui/` + `fusion_lab/visualization/` |
| `simulation.py` | `fusion_lab/domain/parameters.py`, `results.py` y `simulation.py` |
| `requirements.txt` | `requirements.txt` (ejecución) + `requirements-dev.txt` (pruebas) |
| `README.md` | `README.md` + documentos específicos en `docs/` |

## Compatibilidad

La función anterior `simulate(heating_index=..., ...)` se reemplaza en esta línea por `simulate(SimulationParameters(...))`. Este cambio hace explícito el contrato de entrada y agrupa la validación. El prototipo original permanece en la rama estable y no debe ser sobrescrito durante la revisión.

## Publicación segura

1. Crear una rama nueva a partir de la versión estable (`main`).
2. Subir el contenido de esta carpeta a esa rama, conservando las rutas.
3. Revisar el diff entre `main` y la rama nueva.
4. Instalar dependencias y ejecutar `python -m pytest -q`.
5. Probar la aplicación en Streamlit desde esa rama de desarrollo.
6. Aceptar la versión nueva solo después de la revisión humana; no cambiar el despliegue estable automáticamente.

La creación de una rama y su publicación son operaciones distintas: subir el código a GitHub no cambia por sí solo la aplicación que está desplegada.
