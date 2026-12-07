# Arquitectura del Laboratorio Virtual de Fusión

## Objetivo

Separar la interfaz, el modelo educativo y las visualizaciones para que cada parte pueda evolucionar y probarse con menor riesgo. Esta arquitectura conserva el comportamiento didáctico de la versión anterior; no pretende convertirla en un simulador físico de ingeniería.

## Mapa de carpetas

```text
app.py                         Punto de entrada y orquestación Streamlit
fusion_lab/
  domain/
    parameters.py               Parámetros de entrada y validación
    results.py                  Estructura del resultado
    simulation.py               Modelo matemático educativo
  visualization/
    tokamak.py                  Geometría 3D conceptual
    charts.py                   Gráficos temporales y de balance
  ui/
    controls.py                 Controles Streamlit
    dashboard.py                Indicadores resumidos
    sections.py                 Avisos y explicaciones
    theme.py                    Ajustes visuales móviles
tests/
  test_simulation.py            Pruebas del modelo
  test_visualization.py         Pruebas de las figuras Plotly
  test_architecture.py          Límites de dependencias entre capas
  test_streamlit_app.py         Prueba de humo de la interfaz completa

docs/                           Documentación mantenida fuera del código
AGENTS.md                       Reglas de trabajo para agentes
```

## Responsabilidades y límites

| Capa | Puede depender de | No debe encargarse de |
|---|---|---|
| `app.py` | UI, dominio y visualización | Ecuaciones, geometría detallada o validación científica |
| `domain` | NumPy y biblioteca estándar | Streamlit, Plotly o widgets |
| `visualization` | Plotly, NumPy y tipos de resultados | Ejecutar la simulación o mostrar widgets |
| `ui` | Streamlit y tipos del dominio | Implementar ecuaciones físicas |
| `tests` | API pública y herramientas de prueba | Modificar el comportamiento productivo |

Las dependencias de presentación apuntan hacia el dominio. El dominio no conoce la interfaz ni la forma en que sus resultados se dibujan.

## Principios de mantenimiento

- Alta cohesión: cada módulo tiene una responsabilidad identificable.
- Bajo acoplamiento: los módulos se comunican a través de interfaces pequeñas.
- Contratos explícitos: parámetros y resultados usan dataclasses y anotaciones de tipos.
- Pruebas antes de cambios de comportamiento (TDD).
- Documentación externa para contexto de proyecto; comentarios en código solo para decisiones no obvias.
- No duplicar ecuaciones ni mantener distintas implementaciones del mismo comportamiento.

## Cómo añadir una capacidad

1. Definir en qué capa vive la responsabilidad.
2. Diseñar la interfaz mínima entre módulos.
3. Añadir o actualizar pruebas del comportamiento esperado.
4. Implementar sin introducir importaciones circulares.
5. Ejecutar la suite y revisar el diff.
6. Actualizar `CODE_REFERENCE.md`, `DATA_FLOW.md` o `PHYSICS_MODEL.md` según corresponda.
7. Registrar una decisión en `decisions/` cuando el cambio altere la arquitectura.

## Estado de esta versión

Esta es la arquitectura inicial de la rama propuesta para la versión 2.0. El modelo y la interfaz son una reorganización del prototipo anterior, no una nueva validación física. La suite incluye pruebas del modelo numérico didáctico, de la estructura de las figuras, de límites entre capas y una prueba de humo de Streamlit. Ninguna equivale a validar el fenómeno físico de la fusión.
