# PROYECTO CLIMA

## ¿Qué es el proyecto clima?
Es un programa de consola hecho en Python que consulta la temperatura y la velocidad del viento actuales de cinco municipios de Nuevo León o de cualquier lugar del mundo, a partir de las coordenadas que escribe el usuario. Sirve como un proyecto de práctica personal para aprender a consumir una API, una práctica que era relativamente nueva (o bien, tenía muy poca noción al respecto) para mí al momento de iniciar con este proyecto.

## ¿Qué puede hacer quien lo use?
Al ejecutar el programa, el usuario puede:
1. Elegir entre cinco municipios de Nuevo León (Monterrey, Guadalupe, San Nicolás, Juárez y San Pedro) o una ubicación personalizada, escribiendo su latitud y longitud en grados decimales.
2. Ver la temperatura (°C) y la velocidad del viento (km/h) actuales de ese lugar.
3. Elegir si quiere consultar otra ubicación o salir.

El programa valida que la opción del menú sea válida y que las coordenadas sean números dentro de los rangos permitidos (latitud de -90 a 90 y longitud de -180 a 180). También avisa cuando la consulta falla: sin conexión, tiempo agotado o error del servidor.

## ¿Cómo se puede ejecutar?
Requiere Python 3.12 o superior (probado con Python 3.13 en Windows) y la librería `requests`. Desde la terminal, dentro de la carpeta del proyecto:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
python main.py
```

En la opción de ubicación personalizada, las coordenadas se escriben en decimal, y el oeste y el sur llevan signo negativo. Por ejemplo, el centro de Monterrey es aproximadamente latitud `25.69` y longitud `-100.32`.

## ¿De dónde vienen los datos?
De la API gratuita de Open-Meteo (https://open-meteo.com/).
Datos meteorológicos por [Open-Meteo.com](https://open-meteo.com/), bajo licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Su uso gratuito es solo para fines no comerciales.

## ¿Qué conceptos se usaron?
Ciclos `while`, `try` y `except`, validación de datos, f-strings, la librería `requests`, peticiones HTTP GET, conversión de JSON a diccionario con `.json()`, diccionarios anidados, entornos virtuales, funciones con parámetros y `return`, funciones que llaman a otras funciones, devolver varios valores (tuplas) y desempaquetarlos, valores booleanos para controlar el ciclo, `timeout` en las peticiones, revisión del código de estado con `raise_for_status` y excepciones de `requests` (`Timeout`, `ConnectionError`, `HTTPError` y `RequestException`).

## Estructura del programa
- `menu_ciudades()`: muestra el menú, valida la opción y devuelve latitud y longitud. Con la opción de ubicación personalizada usa `pedir_coordenadas()`.
- `pedir_coordenadas()`: pide latitud y longitud, las valida y las devuelve.
- `obtener_clima(latitude, longitude)`: consulta la API y devuelve los datos. Si la consulta falla, levanta una excepción que se maneja en el ciclo principal.
- `mostrar_clima(datos_clima)`: arma el texto con la temperatura y el viento.
- `preguntar_continuar()`: pregunta si se desea consultar otra ubicación y devuelve `True` o `False`.

## Historia del proyecto
- **1 de diciembre:** Primera consulta a la API, personalizable y repetible. Validaciones y manejo de error de conexión.
- **2 de diciembre:** Reorganización del programa en funciones.
- **3 de diciembre:** Manejo de errores de la API.
- **4 de diciembre:** Menú de cinco municipios de Nuevo León con opción de ubicación personalizada.

## Próximos pasos
(A trabajar los próximos días...)
- Guardar las ciudades en una lista de diccionarios y armar el menú con `enumerate`, para no repetir código.
- Mostrar el nombre de la ciudad en el resultado.
- Agregar un archivo `requirements.txt` con las librerías necesarias.