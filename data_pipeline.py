from __future__ import annotations

import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen


OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"

WMO_CODES = {
    0: ("Clear sky", "☀️"),
    1: ("Mainly clear", "🌤️"),
    2: ("Partly cloudy", "⛅"),
    3: ("Overcast", "☁️"),
    45: ("Fog", "🌫️"),
    48: ("Rime fog", "🌫️"),
    51: ("Light drizzle", "🌦️"),
    53: ("Drizzle", "🌦️"),
    55: ("Heavy drizzle", "🌧️"),
    61: ("Light rain", "🌦️"),
    63: ("Rain", "🌧️"),
    65: ("Heavy rain", "🌧️"),
    71: ("Light snow", "🌨️"),
    73: ("Snow", "🌨️"),
    75: ("Heavy snow", "❄️"),
    80: ("Rain showers", "🌦️"),
    81: ("Rain showers", "🌧️"),
    82: ("Heavy showers", "⛈️"),
    95: ("Thunderstorm", "⛈️"),
    96: ("Thunderstorm with hail", "⛈️"),
    99: ("Severe thunderstorm", "⛈️"),
}


def weather_label(code: int | float | None) -> tuple[str, str]:
    if code is None:
        return "Unavailable", "◌"
    return WMO_CODES.get(int(code), ("Mixed conditions", "🌤️"))


def fetch_weather(latitude: float, longitude: float, timeout: float = 6.0) -> dict[str, object]:
    """Fetch current conditions and a seven-day forecast with no API key."""
    params = {
        "latitude": round(float(latitude), 4),
        "longitude": round(float(longitude), 4),
        "current": ",".join(
            [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "precipitation",
                "rain",
                "weather_code",
                "cloud_cover",
                "wind_speed_10m",
                "wind_gusts_10m",
            ]
        ),
        "daily": ",".join(
            [
                "weather_code",
                "temperature_2m_max",
                "temperature_2m_min",
                "precipitation_sum",
                "rain_sum",
                "precipitation_probability_max",
                "wind_speed_10m_max",
                "et0_fao_evapotranspiration",
            ]
        ),
        "forecast_days": 7,
        "timezone": "auto",
    }
    request = Request(f"{OPEN_METEO_URL}?{urlencode(params)}", headers={"User-Agent": "crop-yield-academic-dashboard/2.0"})
    with urlopen(request, timeout=timeout) as response:  # noqa: S310 - fixed trusted endpoint
        return json.loads(response.read().decode("utf-8"))


def reference_weather(state_profile: dict[str, object]) -> dict[str, object]:
    """Offline climate baseline shown when the live service is unavailable."""
    temperature = float(state_profile["temperature"])
    rainfall = float(state_profile["rainfall"])
    humidity = min(90.0, max(30.0, 42 + rainfall / 45))
    return {
        "is_live": False,
        "current": {
            "temperature_2m": temperature,
            "apparent_temperature": temperature,
            "relative_humidity_2m": round(humidity, 1),
            "precipitation": round(rainfall / 365, 1),
            "rain": round(rainfall / 365, 1),
            "weather_code": 2,
            "cloud_cover": round(humidity * 0.72, 1),
            "wind_speed_10m": 10.0,
            "wind_gusts_10m": 17.0,
        },
        "daily": None,
        "timezone": "Reference climate baseline",
    }


def weather_risks(current: dict[str, object]) -> list[tuple[str, str, str]]:
    risks: list[tuple[str, str, str]] = []
    temperature = float(current.get("temperature_2m") or 0)
    humidity = float(current.get("relative_humidity_2m") or 0)
    precipitation = float(current.get("precipitation") or 0)
    wind = float(current.get("wind_gusts_10m") or current.get("wind_speed_10m") or 0)
    if temperature >= 35:
        risks.append(("Heat stress", "High", "Prioritise irrigation timing, mulching, and afternoon field checks."))
    elif temperature <= 8:
        risks.append(("Cold stress", "Medium", "Review frost-sensitive crops and protect young plants where practical."))
    if humidity >= 85:
        risks.append(("Disease pressure", "Medium", "High humidity can favour fungal disease; strengthen scouting and airflow."))
    if precipitation >= 15:
        risks.append(("Waterlogging", "High", "Inspect drainage and avoid unnecessary irrigation or field traffic."))
    if wind >= 35:
        risks.append(("Wind damage", "High", "Secure supports and delay spraying until wind conditions improve."))
    if not risks:
        risks.append(("Weather stress", "Low", "No major threshold alert from the current condition snapshot."))
    return risks
