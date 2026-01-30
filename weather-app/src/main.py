from weather_service import get_weather


def main():
    """
    Permite consultar el clima de una o varias ciudades.
    Funcionalidad avanzada: múltiples ciudades + caché.
    """

    print("🌦️ Aplicación del Clima (Open-Meteo)")
    print("Escribe varias ciudades separadas por coma.")
    print("Ejemplo: Bogotá, Medellín, Madrid")
    print("Escribe 'salir' para terminar.\n")

    while True:
        user_input = input("🏙️ Ingrese ciudad(es): ")

        if user_input.lower() == "salir":
            print("👋 Saliendo de la aplicación.")
            break

        cities = [c.strip() for c in user_input.split(",") if c.strip()]

        if not cities:
            print("❌ Debes ingresar al menos una ciudad válida.")
            continue

        for city in cities:
            try:
                temp = get_weather(city)
                print(f"🌡️ {city}: {temp} °C")
            except ValueError as ve:
                print(f"❌ Error con '{city}': {ve}")
            except RuntimeError as re:
                print(f"⚠️ Error del sistema para '{city}': {re}")

        print("-" * 40)


if __name__ == "__main__":
    main()
