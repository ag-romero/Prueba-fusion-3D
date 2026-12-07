# Validación y pruebas

## Ejecutar

Instalar dependencias de desarrollo:

```bash
python -m pip install -r requirements-dev.txt
```

Ejecutar la suite:

```bash
python -m pytest -q
python -m ruff check .
```

## Cobertura inicial

`tests/test_simulation.py` verifica:

- que el eje temporal cubra la duración solicitada;
- que las series tengan longitudes compatibles;
- que los resultados sean finitos y las magnitudes de estado/pérdidas no negativas;
- que el calentamiento externo coincida con el valor de entrada;
- que se rechacen parámetros fuera de rango, no finitos, booleanos y no escalares;
- que las series del resultado sean copias independientes y de solo lectura;
- que la misma entrada produzca el mismo resultado.

`tests/test_visualization.py` comprueba el número y los tipos de capas de la figura 3D, además de los datos y series usados por los gráficos.

`tests/test_architecture.py` inspecciona las importaciones para impedir que el dominio dependa de Streamlit o Plotly, y que la visualización dependa de Streamlit.

`tests/test_streamlit_app.py` ejecuta una prueba de humo de la página mediante `streamlit.testing.v1.AppTest`. Si Streamlit no está instalado en el entorno de prueba, pytest marca esa prueba como omitida; la integración continua instala las dependencias declaradas y debe ejecutarla.

## Integración continua

El workflow `.github/workflows/tests.yml` ejecuta la suite en Python 3.10–3.13 al recibir cambios en `main` o `version-2` y en pull requests hacia esas ramas. Un job separado ejecuta Ruff en Python 3.12 para revisar errores frecuentes, imports y problemas estáticos básicos. El resultado de GitHub Actions debe revisarse antes de integrar cambios.

## Límites de estas pruebas

Estas pruebas comprueban propiedades del programa y contratos numéricos básicos. No validan experimentalmente las ecuaciones, no certifican precisión física y no prueban un dispositivo de fusión real. La interfaz Streamlit y el despliegue deben probarse además en el entorno donde se publique la aplicación.

## Registro de verificación

Los resultados deben tomarse de la ejecución más reciente de `python -m pytest -q`, `python -m ruff check .` y del workflow de GitHub Actions correspondiente al commit revisado. No conservar un número histórico de pruebas como si describiera automáticamente el estado actual de la rama.
