# Guía histórica de migración desde el prototipo

## Propósito y estado

Este documento registra cómo se organizó originalmente la migración desde el prototipo hacia la generación 2. Sus pasos de publicación son históricos: **no deben utilizarse como procedimiento para iniciar nuevas actualizaciones**.

La rama `main` conserva el prototipo original. La generación 2 continúa en la rama `version-2`, que contiene la base modular y sus versiones de mantenimiento. No se debe reemplazar ni modificar `main` como parte del trabajo habitual de esta línea.

## Correspondencia de archivos

| Prototipo | Generación 2 modular |
|---|---|
| `app.py` (todo en uno) | `app.py` + `fusion_lab/ui/` + `fusion_lab/visualization/` |
| `simulation.py` | `fusion_lab/domain/parameters.py`, `results.py` y `simulation.py` |
| `requirements.txt` | `requirements.txt` (ejecución) + `requirements-dev.txt` (pruebas) |
| `README.md` | `README.md` + documentos específicos en `docs/` |

## Compatibilidad

La función anterior `simulate(heating_index=..., ...)` se reemplazó en la generación 2 por `simulate(SimulationParameters(...))`. Este cambio hace explícito el contrato de entrada y agrupa la validación. El prototipo original permanece separado en `main`.

## Procedimiento vigente

Para planificar y revisar futuras actualizaciones de la generación 2:

1. Consultar `docs/VERSIONING.md` para respetar la política de ramas y versiones.
2. Consultar `docs/PROJECT_MAP.md` para identificar el alcance y las relaciones afectadas.
3. Analizar los contratos, dependencias, pruebas y documentación que podrían cambiar.
4. Implementar los cambios en el contexto de trabajo aprobado y revisar el diff antes de integrarlos.
5. Ejecutar `python -m pytest -q` y `python -m ruff check .`.
6. Actualizar la documentación y el historial de cambios.
7. Solicitar aprobación humana antes de cualquier escritura, integración, publicación o cambio de despliegue.

La rama `main` no forma parte del procedimiento normal de actualización de la generación 2.
