import requests

continuar = 1
while continuar == 1:
    try:
        latitude = float(input("Ingrese su latitud:\n"))
        longitude = float(input("Ingrese su longitud:\n"))
        if (latitude>=-90 and latitude<= 90) and (longitude>=-180 and longitude<=180):
            try: 
                url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m&timezone=auto"
                respuesta = requests.get(url)
                datos_clima = respuesta.json()
                print(f"Temperatura: {datos_clima["current"]["temperature_2m"]} °C\nVelocidad del viento: {datos_clima["current"]["wind_speed_10m"]} km/h")
                while True:
                    try:
                        continuar = int(input("¿Desea consultar los datos de otra ubicación?\n1. Sí\n2. No\n"))
                        if continuar == 1:
                            break
                        elif continuar == 2:
                            print("Saliendo...")
                            break
                        else:
                            print("Opción no válida. Vuelva a intentarlo.")
                    except ValueError:
                        print("Ingrese un valor válido.")
            except requests.ConnectionError:
                print("Error de conexión.")
                break
        else:
            print("Escriba un valor dentro de los rangos admitidos.\n(Latitud de -90 a 90, Longitud de -180 a 180)")
    except ValueError:
        print("Ingrese un valor válido.")