# Laboratorio Virtual de Fusión — versión 2.0.1 (base modular)

Aplicación educativa en Python con una visualización 3D conceptual de un tokamak y un modelo normalizado de balance energético.

> Esta línea de desarrollo reorganiza el prototipo anterior para facilitar su mantenimiento. No representa una nueva validación física: no reproduce ITER ni una central real, y no sirve para diseñar, controlar u operar una instalación.

## Qué cambia en la versión 2.0

- Arquitectura modular: dominio, interfaz y visualización separados.
- Parámetros y resultados con tipos explícitos.
- Validación de entradas centralizada.
- Documentación externa en `docs/` para no llenar el código de comentarios redundantes.
- `AGENTS.md` con reglas de trabajo y gestión selectiva del contexto para agentes.
- Pruebas automatizadas iniciales con pytest y workflow de GitHub Actions para ejecutarlas en varias versiones de Python.

## Estructura

Consulta [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) para el mapa completo y [`docs/DATA_FLOW.md`](docs/DATA_FLOW.md) para las dependencias entre componentes.

## Ejecutar en una computadora

Requiere Python 3.10 o superior. La integración continua comprueba Python 3.10–3.13.

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Ejecutar pruebas

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m ruff check .
```

Las pruebas comprueban contratos del software; no certifican la fidelidad del modelo físico.

## Abrir desde un celular

La aplicación se ejecuta en un servidor compatible con Streamlit y se abre desde el navegador del teléfono. Streamlit no convierte por sí solo este proyecto en una aplicación Android instalable.

Para publicar esta versión, configurar el despliegue para usar la rama de desarrollo y el archivo `app.py` de esta carpeta. Mantener la versión publicada actual apuntando a la rama estable hasta revisar y aceptar la nueva versión.

## Documentación

- [`AGENTS.md`](AGENTS.md): reglas para agentes de programación.
- [`docs/PROJECT_MAP.md`](docs/PROJECT_MAP.md): mapa conceptual vivo de capacidades, relaciones y oportunidades.
- [`docs/VERSIONING.md`](docs/VERSIONING.md): política de generaciones, versiones menores, parches y ramas.
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md): organización del sistema.
- [`docs/CODE_REFERENCE.md`](docs/CODE_REFERENCE.md): catálogo de interfaces, parámetros y funciones.
- [`docs/DATA_FLOW.md`](docs/DATA_FLOW.md): flujo de información.
- [`docs/PHYSICS_MODEL.md`](docs/PHYSICS_MODEL.md): ecuaciones didácticas y límites.
- [`docs/VALIDATION.md`](docs/VALIDATION.md): pruebas y su alcance.
- [`docs/MIGRATION_GUIDE.md`](docs/MIGRATION_GUIDE.md): correspondencia con el prototipo y publicación segura.
- [`docs/CHANGELOG.md`](docs/CHANGELOG.md): historial de esta línea de desarrollo.
- [`docs/decisions/`](docs/decisions/): decisiones arquitectónicas.

## Dependencias

Las dependencias de ejecución están en `requirements.txt`. Herramientas de desarrollo y prueba se mantienen separadas en `requirements-dev.txt`.
