import pytest
from src.weather_service import get_weather


def test_empty_city_raises_value_error():
    """Caso inválido: ciudad vacía"""
    with pytest.raises(ValueError):
        get_weather("")


def test_invalid_city_raises_value_error():
    """Caso inválido: ciudad inexistente"""
    with pytest.raises(ValueError):
        get_weather("CiudadInexistente123456")
