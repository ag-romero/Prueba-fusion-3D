# Política de versionado y evolución

- Estado: aceptada para el Laboratorio Virtual de Fusión.
- Línea vigente: generación 2, desarrollada en la rama `version-2`.
- Alcance: organización de generaciones, actualizaciones, etiquetas y ramas del proyecto.

## 1. Formato

Usamos tres componentes: `MAJOR.MINOR.PATCH`.

Ejemplos: `2.4.0`, `2.4.1`, `2.10.0`.

La notación de tres componentes está inspirada en el versionado semántico, pero el significado de la versión principal se adapta a la estrategia arquitectónica del laboratorio.

| Componente | Cuándo cambia | Significado en este proyecto |
|---|---|---|
| MAJOR | 2.x → 3.0.0 | Comienza una nueva generación porque una evaluación justifica una arquitectura sustancialmente nueva. |
| MINOR | 2.3.0 → 2.4.0 | Se incorporan capacidades o mejoras relevantes que encajan en la arquitectura vigente. |
| PATCH | 2.4.0 → 2.4.1 | Se corrigen errores o se realizan ajustes pequeños sin introducir una capacidad nueva. |

Los números identifican versiones; no representan decimales. Por eso, después de `2.9.0` sigue `2.10.0`, no `2.91`.

## 2. Cuándo iniciar una nueva generación

Una versión principal no se inicia solo por haber alcanzado cierto número. Se inicia cuando una revisión técnica muestra que la arquitectura actual ya no permite evolucionar de forma razonable, mantenible o segura para el alcance educativo del proyecto.

Al llegar a `2.9.0` realizaremos obligatoriamente una evaluación arquitectónica:

1. Revisar acoplamiento, cohesión y límites entre módulos.
2. Revisar dificultades de mantenimiento, pruebas y documentación.
3. Identificar requisitos futuros que la arquitectura actual no pueda absorber razonablemente.
4. Comparar el coste y el riesgo de conservar la arquitectura frente a rediseñarla.
5. Registrar la decisión y sus motivos.

Si la arquitectura sigue siendo adecuada, la línea continúa con `2.10.0`, `2.11.0`, etc. No existe un límite numérico predeterminado.

La evaluación puede adelantarse antes de `2.9.0` si aparece una limitación arquitectónica seria. Tampoco se debe rediseñar el sistema solo para justificar un número de versión.

## 3. Ramas y etiquetas

- `main`: conserva el prototipo original; no se usa como línea de desarrollo de la generación 2.
- `version-2`: contiene la línea de desarrollo de la generación 2 y sus versiones menores y de parche.
- No se crea una rama permanente por cada versión menor. Las versiones estables se identifican mediante etiquetas, por ejemplo `v2.4.0` o `v2.10.0`.
- Una futura rama `version-3` se creará únicamente cuando la evaluación arquitectónica justifique una nueva generación y el responsable del proyecto lo apruebe.
- Las etiquetas y publicaciones se preparan después de revisar los cambios y ejecutar las pruebas pertinentes; no se consideran estables por el mero hecho de tener un número.

## 4. Ciclo de cada actualización

Toda actualización sigue el mapa conceptual del proyecto y este flujo:

1. **Explorar:** revisar `docs/PROJECT_MAP.md` e identificar una necesidad o mejora.
2. **Definir:** describir el objetivo, el alcance y cómo se medirá el resultado.
3. **Analizar impacto:** identificar módulos, interfaces, dependencias, riesgos y documentación afectada.
4. **Planificar:** decidir si corresponde a una capacidad menor, una corrección o una revisión arquitectónica.
5. **Implementar y probar:** realizar cambios acotados y ejecutar pruebas adecuadas.
6. **Revisar:** comprobar el comportamiento, el diff y los límites del modelo educativo.
7. **Documentar:** actualizar el mapa, las referencias y el historial que correspondan.
8. **Versionar:** asignar una etiqueta estable solo cuando la actualización haya sido revisada y aceptada.

## 5. Principios

- El mapa conceptual es una herramienta de planificación, no una promesa de que todas las ideas se implementarán.
- Una mejora debe aportar valor y encajar en los límites de la arquitectura.
- No se agregan funciones solo para aumentar el número de versión.
- La documentación debe distinguir funciones implementadas, trabajo en curso e ideas futuras.
- Los cambios de arquitectura deben justificarse con evidencia del código, las pruebas y las necesidades del proyecto.
- La aprobación del responsable sigue siendo necesaria para operaciones de publicación, despliegue o integración que la requieran.
