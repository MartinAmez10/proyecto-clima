import requests


def pedir_coordenadas():
    while True:
        try:
            latitude = float(input("Ingrese la latitud:\n"))
            longitude = float(input("Ingrese la longitud:\n"))
            if (latitude>=-90 and latitude<= 90) and (longitude>=-180 and longitude<=180):
                return latitude,longitude
            else:
                print("Escriba un valor dentro de los rangos admitidos.\n(Latitud de -90 a 90, Longitud de -180 a 180)")
        except ValueError:
            print("Ingrese un valor válido.")

def obtener_clima(latitude,longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m&timezone=auto"
    respuesta = requests.get(url,timeout=10)
    respuesta.raise_for_status()
    datos_clima = respuesta.json()
    return datos_clima

def mostrar_clima(datos_clima):
    return f"Temperatura: {datos_clima["current"]["temperature_2m"]} °C\nVelocidad del viento: {datos_clima["current"]["wind_speed_10m"]} km/h"

def preguntar_continuar():
    while True:
        try:
            querer_continuar = int(input("¿Desea consultar los datos de otra ubicación?\n1. Sí\n2. No\n"))
            if querer_continuar == 1:
                return True
            elif querer_continuar == 2:
                print("Saliendo...")
                return False
            else:
                print("Opción no válida. Vuelva a intentarlo.")
        except ValueError:
            print("Ingrese un valor válido.")

querer_continuar = True
while querer_continuar is True:
    latitude,longitude = pedir_coordenadas()
    try:
        clima_obtenido = obtener_clima(latitude,longitude)
        respuesta_clima = mostrar_clima(clima_obtenido)
        print(respuesta_clima)
    except requests.Timeout:
        print("Excedido el tiempo limite de la solicitud.")
        break
    except requests.ConnectionError:
        print("Error de conexión.")
        break
    except requests.HTTPError:
        print("Error de codigo.")
        break
    except requests.RequestException:
        print("Ha ocurrido un error.")
        break
    querer_continuar = preguntar_continuar()