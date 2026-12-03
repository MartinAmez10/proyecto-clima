# PROYECTO CLIMA

## ¿Qué es el proyecto clima?
Es un programa de consola hecho en Python que consulta la temperatura y la velocidad del viento actuales de cualquier lugar del mundo, a partir de las coordenadas que escribe el usuario. Sirve como un proyecto de práctica personal para aprender a consumir una API, una práctica que era relativamente nueva (o bien, tenía muy poca noción al respecto) para mí al momento de iniciar con este proyecto.

## ¿Qué puede hacer quien lo use?
Al ejecutar el programa, el usuario puede:
1. Escribir la latitud y la longitud de un lugar, en grados decimales.
2. Ver la temperatura (°C) y la velocidad del viento (km/h) actuales de ese lugar.
3. Elegir si quiere consultar otra ubicación o salir.

El programa valida que los datos sean números y que estén dentro de los rangos permitidos (latitud de -90 a 90 y longitud de -180 a 180). También avisa si no hay conexión a internet.

## ¿Cómo se puede ejecutar?
Requiere Python 3.12 o superior (probado con Python 3.13 en Windows) y la librería `requests`. Desde la terminal, dentro de la carpeta del proyecto:

```
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
python main.py
```

Las coordenadas se escriben en decimal, y el oeste y el sur llevan signo negativo. Por ejemplo, el centro de Monterrey es aproximadamente latitud `25.69` y longitud `-100.32`.

## ¿De dónde vienen los datos?
De la API gratuita de Open-Meteo (https://open-meteo.com/).
Datos meteorológicos por [Open-Meteo.com](https://open-meteo.com/), bajo licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Su uso gratuito es solo para fines no comerciales.

## ¿Qué conceptos se usaron?
Ciclos `while`, `try` y `except`, validación de datos, f-strings, la librería `requests`, peticiones HTTP GET, conversión de JSON a diccionario con `.json()`, diccionarios anidados, manejo de errores de conexión, entornos virtuales, funciones con parámetros y `return`, devolver varios valores (tuplas) y desempaquetarlos, `None` para indicar que no hay resultado y valores booleanos para controlar el ciclo, `timeout` en las peticiones, revisión del código de estado con `raise_for_status` y excepciones de `requests` (`Timeout`, `ConnectionError`, `HTTPError` y `RequestException`).

## Estructura del programa
- `pedir_coordenadas()`: pide latitud y longitud, las valida y las devuelve.
- `obtener_clima(latitude, longitude)`: consulta la API y devuelve los datos. Si la consulta falla, levanta una excepción que se maneja en el ciclo principal.
- `mostrar_clima(datos_clima)`: arma el texto con la temperatura y el viento.
- `preguntar_continuar()`: pregunta si se desea consultar otra ubicación y devuelve `True` o `False`.

## Historia del proyecto
- **1 de diciembre:** Primera consulta a la API, personalizable y repetible. Validaciones y manejo de error de conexión.
- **2 de diciembre:** Reorganización del programa en funciones.
- **3 de diciembre:** Manejo de errores de la API.

## Próximos pasos
(A trabajar los próximos días...)
- Ofrecer un menú de ciudades de Nuevo León, con la opción de ingresar coordenadas propias.