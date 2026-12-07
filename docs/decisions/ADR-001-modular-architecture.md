# ADR-001: Arquitectura modular y documentación externa

- Estado: Aceptada para la línea de desarrollo 2.0.
- Contexto: el prototipo inicial concentraba interfaz, cálculo y geometría en pocos archivos. Se acordó priorizar la capacidad de actualización y la supervisión humana.
- Decisión: separar dominio, visualización e interfaz; mantener `app.py` como orquestador; documentar arquitectura y contratos en `docs/`; mantener los comentarios en código al mínimo útil; incorporar pruebas desde los cambios de comportamiento.
- Consecuencias positivas: responsabilidades más claras, pruebas aisladas del modelo, menor mezcla de dependencias y contexto más selectivo para agentes.
- Costes: más archivos y una necesidad explícita de mantener contratos y documentos alineados con el código.
- Salvaguarda: ni documentación ni pruebas se consideran evidencia suficiente por sí solas; revisar implementación, requisitos, pruebas y resultados.
