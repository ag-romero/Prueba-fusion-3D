# ADR-002: Política de versionado por generaciones arquitectónicas

- Estado: Aceptada.
- Fecha: 2026-12-07.
- Contexto: el proyecto necesita distinguir las generaciones que justifican una arquitectura nueva de las mejoras frecuentes que deben caber en la arquitectura vigente.
- Decisión:
  - Usar el formato `MAJOR.MINOR.PATCH` con semántica adaptada al proyecto.
  - Incrementar `MAJOR` cuando una evaluación técnica justifique una nueva generación arquitectónica.
  - Incrementar `MINOR` para capacidades y mejoras relevantes que encajen en la generación actual.
  - Incrementar `PATCH` para correcciones y ajustes pequeños sin nuevas capacidades.
  - Realizar una revisión arquitectónica obligatoria al llegar a `2.9.0`. Si la arquitectura sigue siendo adecuada, continuar con `2.10.0`, `2.11.0`, etc.
  - Permitir una revisión anticipada si aparece una limitación seria; no cambiar de generación solo por alcanzar un número.
  - Mantener `main` como prototipo original y desarrollar la línea 2.x en `version-2`, sin crear una rama permanente por cada versión menor. Marcar versiones estables con etiquetas.
  - Mantener `docs/PROJECT_MAP.md` como mapa conceptual vivo para orientar las propuestas y registrar el estado real de las capacidades.
- Consecuencias positivas: las decisiones arquitectónicas se basan en necesidades verificables; se evitan ramas innecesarias y se planifican mejoras en relación con el resto del sistema.
- Costes: el mapa conceptual, la política de versiones y la documentación técnica requieren mantenimiento continuo.
- Salvaguarda: las propuestas del mapa no equivalen a funcionalidades implementadas. Las etiquetas, integraciones y despliegues requieren revisión y aprobación correspondientes.
