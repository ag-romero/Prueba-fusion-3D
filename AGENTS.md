# Instrucciones para agentes de desarrollo

## Propósito

Mantener y ampliar el Laboratorio Virtual de Fusión de forma modular, verificable y comprensible. Es una aplicación educativa; no es software de ingeniería nuclear.

## Contexto: leer lo necesario, no todo

1. Comenzar por este archivo.
2. Consultar `docs/ARCHITECTURE.md` y `docs/DATA_FLOW.md` para cambios que afecten a más de un módulo.
3. Leer `docs/CODE_REFERENCE.md` solo para las interfaces relacionadas con la tarea.
4. Leer `docs/PHYSICS_MODEL.md` antes de modificar ecuaciones, parámetros o explicaciones físicas.
5. Inspeccionar el código y las pruebas concretas antes de proponer cambios. No cargar todos los archivos del repositorio sin necesidad: mantener el contexto enfocado.

## Fuentes de verdad y documentación obsoleta

- No asumir que un comentario, docstring, README, documento o respuesta anterior describe el comportamiento actual.
- Verificar la implementación vigente y ejecutar las pruebas pertinentes.
- Las pruebas describen comportamiento esperado, pero también pueden estar incompletas u obsoletas. Comparar su intención con los requisitos y el código; no tratarlas como verdad incuestionable.
- Si código, documentación, pruebas o requisitos se contradicen, detener la conclusión, identificar la discrepancia y explicar qué evidencia falta.
- Nunca declarar una función "comprobada", "segura", "validada" o "correcta" solo porque la documentación lo diga.
- Al informar validaciones, indicar qué comandos se ejecutaron y cuáles no se pudieron ejecutar. No inventar resultados.

## Reglas de arquitectura

- `app.py` coordina la aplicación; no debe contener ecuaciones, geometría 3D ni componentes grandes de interfaz.
- `fusion_lab/domain/` contiene parámetros, resultados y cálculos. No debe importar Streamlit ni Plotly.
- `fusion_lab/visualization/` construye figuras a partir de resultados; no debe ejecutar la simulación ni controlar Streamlit.
- `fusion_lab/ui/` contiene controles y componentes de interfaz; convierte interacciones en parámetros del dominio.
- Las dependencias deben fluir hacia el dominio, no desde el dominio hacia la interfaz.
- Evitar dependencias circulares y estado global mutable.
- Mantener interfaces públicas pequeñas y tipadas.
- No crear un módulo nuevo si su responsabilidad cabe claramente en uno existente.

## Documentación y comentarios

- La documentación de arquitectura y contexto vive principalmente en `docs/`.
- Mantener el código legible mediante nombres claros y tipos; no describir línea por línea lo que el código ya expresa.
- Usar docstrings breves para contratos de funciones y clases públicas.
- Añadir comentarios en el código solo cuando expliquen una decisión, una limitación o un motivo no evidente.
- No usar comentarios como registro de pruebas pasadas ni afirmar que un comportamiento está validado.
- Cuando cambie una interfaz pública, actualizar `docs/CODE_REFERENCE.md` y las guías afectadas.
- Cuando cambie el flujo entre módulos, actualizar `docs/DATA_FLOW.md`.
- Cuando cambie una ecuación o una simplificación, actualizar `docs/PHYSICS_MODEL.md`.
- Registrar decisiones estructurales relevantes en `docs/decisions/`.

## Pruebas: enfoque TDD

Para cambios de comportamiento:

1. Definir el comportamiento esperado y escribir una prueba que lo compruebe.
2. Ejecutar la prueba para confirmar que detecta la ausencia o el fallo esperado, cuando sea viable.
3. Implementar el cambio mínimo.
4. Ejecutar pruebas específicas y después la suite completa.
5. Revisar los cambios y actualizar documentación.

Comando de pruebas: `python -m pytest -q`.

No modificar una prueba solo para hacer pasar una implementación incorrecta. Las pruebas numéricas verifican el código, no certifican la validez física del modelo.

## Cambios y control de versiones

- Trabajar en una rama de desarrollo, nunca directamente en `main`.
- No fusionar, publicar, desplegar ni eliminar ramas sin autorización explícita del responsable del proyecto.
- Antes de modificar archivos existentes, inspeccionar su versión actual y el historial relevante.
- Mantener cambios pequeños y con mensajes de commit descriptivos.
- No añadir dependencias sin justificar su necesidad y actualizar los archivos de dependencias y documentación.

## Límites del modelo físico

- Todos los índices y coeficientes del modelo son ilustrativos y normalizados.
- No describirlos como kelvin, segundos, megavatios, datos de ITER ni parámetros de una instalación real.
- No afirmar que la geometría esquemática calcula campos magnéticos, MHD, transporte real o trayectorias físicas.
- No usar el programa para diseñar, operar, controlar o predecir una instalación nuclear real.
- Toda ampliación física debe distinguir claramente entre explicación conceptual, ecuación ilustrativa y resultado verificado.
