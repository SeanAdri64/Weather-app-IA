import requests
import time

# =========================
# Configuración de caché
# =========================
CACHE_TTL_SECONDS = 300  # 5 minutos
_weather_cache = {}     # { city_lower: {"timestamp": float, "temperature": float} }


def get_weather(city: str) -> float:
    """
    Obtiene la temperatura actual de una ciudad utilizando la API de Open-Meteo,
    con soporte de caché para evitar llamadas innecesarias.

    Seguridad y buenas prácticas:
    - No se almacenan claves API (Open-Meteo es público).
    - Se valida la entrada del usuario.
    - Se maneján errores de red y respuestas inválidas.

    Parámetros:
        city (str): Nombre de la ciudad a consultar.

    Retorna:
        float: Temperatura actual en grados Celsius (°C).

    Excepciones:
        ValueError: Si la ciudad está vacía o no se encuentra.
        RuntimeError: Si ocurre un error al comunicarse con la API.

    Ejemplo:
        >>> temp = get_weather("Bogotá")
        >>> print(temp)
    """

    if not city or not city.strip():
        raise ValueError("El nombre de la ciudad no puede estar vacío.")

    city_key = city.strip().lower()
    current_time = time.time()

    # =========================
    # 1. Verificar caché
    # =========================
    if city_key in _weather_cache:
        cached_entry = _weather_cache[city_key]
        age = current_time - cached_entry["timestamp"]

        if age < CACHE_TTL_SECONDS:
            print(f"📦 Usando datos desde caché para {city}.")
            return cached_entry["temperature"]
        else:
            print(f"⏰ Caché expirado para {city}. Consultando API.")

    # =========================
    # 2. Geocoding (Ciudad -> Lat/Lon)
    # =========================
    geocode_url = "https://geocoding-api.open-meteo.com/v1/search"
    geocode_params = {
        "name": city,
        "count": 1,
        "language": "es",
        "format": "json"
    }

    try:
        geo_response = requests.get(geocode_url, params=geocode_params, timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()
    except requests.RequestException as e:
        raise RuntimeError(f"Error al consultar el servicio de geocoding: {e}")

    if "results" not in geo_data or len(geo_data["results"]) == 0:
        raise ValueError(f"No se encontraron resultados para la ciudad: {city}")

    latitude = geo_data["results"][0]["latitude"]
    longitude = geo_data["results"][0]["longitude"]

    # =========================
    # 3. Clima actual
    # =========================
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }

    try:
        weather_response = requests.get(weather_url, params=weather_params, timeout=10)
        weather_response.raise_for_status()
        weather_data = weather_response.json()
    except requests.RequestException as e:
        raise RuntimeError(f"Error al consultar el servicio del clima: {e}")

    if "current_weather" not in weather_data:
        raise RuntimeError("No se pudo obtener la información del clima.")

    temperature = weather_data["current_weather"]["temperature"]

    # =========================
    # 4. Guardar en caché
    # =========================
    _weather_cache[city_key] = {
        "timestamp": current_time,
        "temperature": temperature
    }

    print(f"💾 Datos guardados en caché para {city}.")
    return temperature
