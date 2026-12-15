from datetime import datetime, timedelta


def wind_degree_to_direction(str_wind_degree):
    """
    Convert wind degree to wind direction.

    Parameters:
    str_wind_degree (str): Wind degree from API (0 to 360)

    Returns:
    str: Wind direction (e.g., N, NE, E, etc.)
         Or message "API Wind Degree data format error!"
    """
    try:
        wind_degree = int(str_wind_degree)
    except ValueError:
        return "API Wind Degree data format error!"

    directions = [
        "N", "NNE", "NE", "ENE",
        "E", "ESE", "SE", "SSE",
        "S", "SSW", "SW", "WSW",
        "W", "WNW", "NW", "NNW",
    ]
    index = int((wind_degree + 11.25) // 22.5) % 16
    return directions[index]


def unix_timestamp_to_localtime(str_unix_timestamp, str_timezone_offset_seconds):
    """
    Convert unix timestamp to localtime (for sunrise and sunset).

    Parameters:
    str_unix_timestamp (str): Unix timestamp (e.g., "1717715516")
    str_timezone_offset_seconds (str): timezone offset in seconds (e.g., "28800" for UTC+8)

    Returns:
    str: local_time (e.g., "07:11 AM")
         Or error message string.
    """
    try:
        unix_timestamp = int(str_unix_timestamp)
    except ValueError:
        return "API sunset/sunrise data format error!"

    try:
        timezone_offset_seconds = int(str_timezone_offset_seconds)
    except ValueError:
        return "API timezone data format error!"

    utc_time = datetime.utcfromtimestamp(unix_timestamp)
    local_time = utc_time + timedelta(seconds=timezone_offset_seconds)
    return local_time.strftime("%I:%M %p")


def convert_temperature(str_temperature_kelvin, temperature_unit):
    """
    Convert temperature in Kelvin to Celsius or Fahrenheit.

    Parameters:
    str_temperature_kelvin (str): temperature in Kelvin (e.g., "291.19")
    temperature_unit (str): "C" for Celsius, "F" for Fahrenheit

    Returns:
    str: temperature with unit symbol or error message.
    """
    try:
        temperature_k = float(str_temperature_kelvin)
    except ValueError:
        return "API temperature data format error!"

    unit = str(temperature_unit).upper()
    if unit not in ("C", "F"):
        return "Temperature unit must either be 'C' or be 'F'!"

    if unit == "C":
        temperature_c = temperature_k - 273.15
        return f"{temperature_c:.1f}"

    temperature_f = temperature_k * 9 / 5 - 459.67
    return f"{temperature_f:.1f}"
