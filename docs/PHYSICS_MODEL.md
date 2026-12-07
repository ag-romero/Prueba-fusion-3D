# Modelo matemático educativo

## Alcance

El programa conserva un balance energético simplificado con índices normalizados. Sus coeficientes fueron elegidos para una demostración de aula estable y legible. No son datos experimentales ni parámetros de ITER o de otra instalación. El modelo no representa el transporte real de plasma, la magnetohidrodinámica, la turbulencia, el confinamiento real ni la dinámica de partículas.

## Estructura conceptual

El índice térmico cambia según un balance esquemático:

```text
cambio del índice térmico =
    calentamiento externo
  + fracción ilustrativa del aporte de fusión
  - pérdidas de transporte
  - pérdidas radiativas
```

El programa lo integra con un paso explícito de Euler. Las funciones y constantes concretas están en `fusion_lab/domain/simulation.py`.

## Interpretación de parámetros

- `heating_index`: escala relativa del aporte externo.
- `confinement_index`: modifica inversamente el término ilustrativo de pérdidas de transporte.
- `fuel_density_index`: modifica los términos ilustrativos de fusión y radiación.
- `duration` y `dt`: determinan el intervalo y la resolución temporal numérica del ejemplo. `dt` es el paso máximo solicitado; el programa ajusta el paso efectivo para que el eje temporal termine exactamente en `duration`.

No traducir estos índices a kelvin, segundos, megavatios o densidades físicas.

## Qué puede concluirse

Se pueden observar las consecuencias internas de las ecuaciones simplificadas al cambiar los índices. No se pueden inferir rendimiento, viabilidad, estabilidad, seguridad ni comportamiento de una central real.

## Política para futuras ampliaciones

Toda nueva ecuación debe incluir: objetivo pedagógico, variables y unidades (o declaración explícita de que son adimensionales), supuestos, límites de validez, referencia técnica apropiada cuando corresponda y pruebas numéricas. Una prueba que verifica que el código ejecuta una ecuación no demuestra que la ecuación describa correctamente un plasma real.
