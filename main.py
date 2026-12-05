import requests


def menu_ciudades():
    while True:
        try:
            opcion = int(input("Seleccione la ciudad de la cual desea consultar datos:\n1.- Monterrey\n2.- Guadalupe\n3.- San Nicolás\n4.- Juárez\n5.- San Pedro\n6.- Ubicación personalizada\n"))
            if opcion == 1:
                latitude = 25.6714
                longitude = -100.3086
                return latitude, longitude
            elif opcion == 2:
                latitude = 25.6716
                longitude = -100.2145
                return latitude, longitude
            elif opcion == 3:
                latitude = 25.7417
                longitude = -100.3022
                return latitude, longitude
            elif opcion == 4:
                latitude = 25.6473
                longitude = -100.0945
                return latitude, longitude
            elif opcion == 5:
                latitude = 25.6643
                longitude = -100.4023
                return latitude, longitude
            elif opcion == 6:
                latitude,longitude = pedir_coordenadas()
                return latitude,longitude
            else:
                print("Opción no válida. Vuelva a intentarlo.")
        except ValueError:
            print("Ingrese un valor válido.")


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
    latitude,longitude = menu_ciudades()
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
        print("Error de código.")
        break
    except requests.RequestException:
        print("Ha ocurrido un error.")
        break
    querer_continuar = preguntar_continuar()