# Laboratorio virtual de fusión — versión adaptable a celular

Aplicación educativa en Python con visualización 3D conceptual de un tokamak y un modelo simplificado de balance energético.

## Cómo usarla desde un celular

La aplicación se abre en el navegador del teléfono (Chrome, Firefox, etc.) una vez que está publicada en un servidor. Streamlit no genera por sí solo una aplicación Android instalable.

1. Publicá esta carpeta en un servicio compatible con Streamlit, o ejecutala en una computadora que actúe como servidor.
2. Abrí la dirección web de la aplicación desde el celular.
3. Para explorar el tokamak 3D, arrastrá con un dedo para rotar y pellizcá para acercar o alejar.
4. Tocá **Ajustar parámetros del modelo** para desplegar los controles.

## Ejecutar en una computadora

Requiere Python 3.10 o superior.

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Alcance y limitaciones

Es un recurso didáctico. Las variables y coeficientes están normalizados; no representan kelvin, segundos, megavatios ni parámetros reales de ITER. La geometría 3D es esquemática y no calcula campos magnéticos, magnetohidrodinámica ni trayectorias físicas. No sirve para diseñar, controlar ni predecir el funcionamiento de un reactor real.
