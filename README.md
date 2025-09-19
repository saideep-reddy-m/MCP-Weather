# MCP Weather Server

A Model Context Protocol (MCP) server that provides weather data tools for Claude and other MCP clients. This server integrates with the Open-Meteo API to fetch current weather conditions, forecasts, and location data.

## Features

- **Current Weather**: Get real-time weather conditions for any location
- **Weather Forecast**: Retrieve weather forecasts up to 16 days ahead
- **Location Search**: Find coordinates for locations by name using geocoding

## Prerequisites

- Python 3.12+
- `uv` package manager ([installation guide](https://docs.astral.sh/uv/getting-started/installation/))
- Claude Desktop app (for MCP integration)

## Quick Start

1. Navigate to the project directory:
   ```bash
   cd mcp-server-weather
   ```

2. Run the setup script:
   ```bash
   python setup.py
   ```

3. Test the server:
   ```bash
   source .venv/bin/activate && python test_server.py
   ```

## Manual Installation

If you prefer manual setup:

1. Create and activate virtual environment:
   ```bash
   uv venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   uv sync
   ```

## Testing with MCP Inspector

Test your server using the built-in MCP Inspector:

```bash
mcp dev server.py
```

Then open http://localhost:5173 in your browser to interact with the tools.

## Available Tools

### get_current_weather
Get current weather conditions for a specific location.

**Parameters:**
- `latitude` (float): Latitude coordinate
- `longitude` (float): Longitude coordinate

**Example:**
```json
{
  "latitude": 40.7128,
  "longitude": -74.0060
}
```

### get_forecast
Get weather forecast for a location.

**Parameters:**
- `latitude` (float): Latitude coordinate
- `longitude` (float): Longitude coordinate
- `days` (int, optional): Number of forecast days (1-16, default: 7)

**Example:**
```json
{
  "latitude": 40.7128,
  "longitude": -74.0060,
  "days": 5
}
```

### get_location
Search for locations by name to get their coordinates.

**Parameters:**
- `query` (string): Location name to search for

**Example:**
```json
{
  "query": "New York City"
}
```

## Integration with Claude Desktop

To use this server with Claude Desktop, add it to your MCP configuration:

1. Open Claude Desktop settings
2. Add this server configuration:

```json
{
  "mcpServers": {
    "weather": {
      "command": "uv",
      "args": ["run", "python", "/path/to/mcp-server-weather/server.py"],
      "cwd": "/path/to/mcp-server-weather"
    }
  }
}
```

Replace `/path/to/mcp-server-weather` with the actual path to your project directory.

## API Data Source

This server uses the [Open-Meteo API](https://open-meteo.com/), which provides:
- Free weather data with no API key required
- Global coverage
- High-quality meteorological data
- Reliable geocoding services

## Example Usage

Once integrated with Claude, you can ask questions like:
- "What's the current weather in Tokyo?"
- "Give me a 5-day forecast for London"
- "Find the coordinates for San Francisco"

The server will automatically fetch the data and provide comprehensive weather information.