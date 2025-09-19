from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("weather")

# Constants
OPENMETEO_API_BASE = "https://api.open-meteo.com/v1"
GEOCODING_API_BASE = "https://geocoding-api.open-meteo.com/v1"
USER_AGENT = "weather-app/1.0"

# Helper function to make a request to the Open-Meteo API
async def make_openmeteo_request(url: str) -> dict[str, Any] | None:
    """Make a request to the Open-Meteo API with proper error handling."""
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json"
    }
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception:
            return None

@mcp.tool()
async def get_current_weather(latitude: float, longitude: float) -> str:
    """Get current weather for a location.
    
    Args:
        latitude: Latitude of the location
        longitude: Longitude of the location
    """
    
    url = f"{OPENMETEO_API_BASE}/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,is_day,showers,cloud_cover,wind_speed_10m,wind_direction_10m,pressure_msl,snowfall,precipitation,relative_humidity_2m,apparent_temperature,rain,weather_code,surface_pressure,wind_gusts_10m"
    
    data = await make_openmeteo_request(url)
    
    if not data:
        return "Unable to fetch current weather data for this location."
    
    return str(data)

@mcp.tool()
async def get_forecast(latitude: float, longitude: float, days: int = 7) -> str:
    """Get weather forecast for a location.
    
    Args:
        latitude: Latitude of the location
        longitude: Longitude of the location  
        days: Number of days to forecast (1-16, default: 7)
    """
    
    # Limit days to valid range
    days = max(1, min(16, days))
    
    url = f"{OPENMETEO_API_BASE}/forecast?latitude={latitude}&longitude={longitude}&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,rain_sum,showers_sum,snowfall_sum,precipitation_hours,wind_speed_10m_max,wind_gusts_10m_max,wind_direction_10m_dominant&forecast_days={days}"
    
    data = await make_openmeteo_request(url)
    
    if not data:
        return f"Unable to fetch {days}-day forecast for this location."
    
    return str(data)

@mcp.tool()
async def get_location(query: str) -> str:
    """Search for locations by name to get coordinates.
    
    Args:
        query: Location name to search for (e.g., "New York", "London", "Tokyo")
    """
    
    url = f"{GEOCODING_API_BASE}/search?name={query}&count=5&language=en&format=json"
    
    data = await make_openmeteo_request(url)
    
    if not data or not data.get("results"):
        return f"No locations found for '{query}'"
    
    return str(data)

if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport='stdio')