# Mapa conceptual del Laboratorio Virtual de Fusión

- Estado: mapa inicial y vivo de planificación.
- Base observada: documentación de la arquitectura 2.0 en la rama `version-2`.
- Propósito: ordenar capacidades, mostrar sus relaciones y planificar futuras actualizaciones sin confundir ideas con funciones implementadas.

> Este mapa es conceptual. No sustituye los diagramas técnicos de arquitectura ni afirma que las ideas futuras ya existan en el programa.

## 1. Mapa general

```text
                    LABORATORIO VIRTUAL DE FUSIÓN
                                  |
          +-----------------------+-----------------------+
          |                       |                       |
       DOMINIO                VISUALIZACIÓN             INTERFAZ
   modelo educativo         representaciones          interacción
          |                       |                       |
   +------+------+          +-----+------+          +-----+------+
   |             |          |            |          |            |
Parámetros   Resultados   Tokamak 3D   Gráficos    Controles   Paneles
   |             ^          ^            ^          |            |
   +--> Simulación ---------+------------+<---------+            |
                 |                                                |
                 +---------------- datos -------------------------+

       DOCUMENTACIÓN, PRUEBAS Y VERSIONADO atraviesan todo el proyecto.
```

El flujo conceptual previsto es: la interfaz recoge parámetros; el dominio valida y ejecuta el modelo educativo; los resultados alimentan paneles y visualizaciones. La visualización representa resultados, pero no modifica ni gobierna los cálculos del dominio.

## 2. Capacidades de la generación 2.0

La documentación de la rama describe estas responsabilidades como parte de la base modular:

| Área | Responsabilidad | Estado de referencia |
|---|---|---|
| Dominio | Parámetros y validación de entradas | Base 2.0 documentada |
| Dominio | Resultados tipados | Base 2.0 documentada |
| Dominio | Modelo matemático educativo y normalizado | Base 2.0 documentada |
| Visualización | Geometría conceptual del tokamak | Base 2.0 documentada |
| Visualización | Gráficos de evolución y balance | Base 2.0 documentada |
| Interfaz | Controles, paneles, secciones y tema móvil | Base 2.0 documentada |
| Calidad | Pruebas automatizadas y límites entre capas | Base 2.0 documentada |
| Documentación | Arquitectura, flujo, modelo físico y referencia de código | Base 2.0 documentada |

La tabla refleja lo que la documentación de la arquitectura declara; antes de una modificación concreta se debe comprobar el código y las pruebas actuales.

## 3. Áreas de exploración futuras

Estas son oportunidades para investigar y priorizar. No son funciones implementadas ni quedan asignadas irrevocablemente a una versión.

| Área | Posibles capacidades | Preguntas de diseño |
|---|---|---|
| Reacciones de fusión | Explicación visual de la reacción deuterio-tritio y sus productos | ¿Qué magnitudes se mostrarán y cuáles serán solo ilustrativas? |
| Partículas | Representación de partículas en el plasma | ¿Qué relación tendrán con los parámetros y resultados del modelo? |
| Estado del plasma | Capas visuales para representar condiciones del modelo | ¿Qué variables las controlan y qué límites tiene esa representación? |
| Animación | Reproducción, pausa y reinicio de secuencias | ¿Cómo se separa el reloj visual del cálculo del dominio? |
| Tokamak 3D | Cámara, interior y niveles de detalle | ¿Qué es geometría esquemática y qué representa datos del modelo? |
| Análisis energético | Más gráficos, indicadores y explicaciones del balance | ¿Qué ecuaciones, unidades y supuestos se documentan? |

Las propuestas se priorizarán una actualización a la vez mediante la política de `docs/VERSIONING.md`.

## 4. Reglas de relación entre áreas

- El dominio es responsable de los parámetros, validaciones, cálculos y resultados.
- La interfaz presenta controles y comunica entradas al dominio; no implementa ecuaciones físicas.
- La visualización transforma resultados y estados en figuras; no ejecuta ni altera la simulación.
- Las animaciones, cuando se diseñen, serán una capa de presentación sincronizada con datos o estados definidos; no controlarán la física.
- Las nuevas capacidades deben declarar entradas, salidas, dependencias, responsable y pruebas.
- No se debe añadir un módulo nuevo si una responsabilidad existente puede ampliarse sin aumentar el acoplamiento.

## 5. Niveles de fidelidad

Para evitar que una representación atractiva se confunda con una simulación física validada, cada capacidad se debe clasificar:

1. **Visualización educativa:** esquemas, partículas y animaciones que ayudan a explicar conceptos.
2. **Modelo físico simplificado:** ecuaciones y magnitudes aproximadas con unidades, supuestos y fuentes documentadas.
3. **Modelado avanzado:** modelos especializados que requerirían validación científica, datos y herramientas adicionales.

La base 2.0 es un modelo educativo y normalizado. No reproduce ITER ni una central real, ni calcula campos magnéticos reales, MHD, turbulencia, transporte de partículas o trayectorias físicas verificadas.

## 6. Mantenimiento del mapa

Antes de cada actualización, revisar las áreas afectadas y registrar el objetivo y el impacto previsto. Después de implementarla, marcar qué cambió, qué se probó y qué sigue siendo una propuesta. No cambiar el estado de una capacidad a “implementada” sin verificar el código y las pruebas.
