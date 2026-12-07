# Historial de cambios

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
