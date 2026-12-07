# Historial de cambios

## 2.0.1 — correcciones de mantenimiento

- Se rechazan booleanos y entradas que no sean escalares reales en los parámetros del modelo.
- Los resultados realizan copias independientes de sus arreglos NumPy y los exponen como solo lectura.
- Se sustituyó el argumento obsoleto `use_container_width` por `width="stretch"` y se elevó la versión mínima de Streamlit a 1.51, que admite ese parámetro.
- Se incorporó Ruff como comprobación estática automática en integración continua.
- Se ampliaron las pruebas para cubrir los casos de validación y la inmutabilidad de los resultados.
- No se agregaron capacidades ni funciones visibles nuevas al simulador.

## 2.0.0 — base modular inicial

- Separación del punto de entrada, el dominio, la interfaz y la visualización.
- Parámetros y resultados tipados mediante dataclasses.
- Validación centralizada de entradas del modelo.
- Documentación externa de arquitectura, referencia de código, flujo de datos y modelo educativo.
- Instrucciones para agentes en `AGENTS.md`.
- Pruebas automatizadas iniciales para el contrato del modelo.
- La interfaz y el modelo siguen siendo educativos y normalizados; no se afirma una mayor fidelidad física.

## Revisión antes de incorporar la versión modular

- Se añadieron comprobaciones automáticas de los límites de dependencias entre capas.
- Se añadió una prueba de humo de la aplicación Streamlit mediante AppTest, ejecutada en entornos que instalan las dependencias de ejecución.
- Se alineó la documentación de arquitectura y validación con la suite real.
