#!/usr/bin/env python3
"""
Simple test script to verify the weather server functions work correctly.
Run this to test the API calls without MCP.
"""

import asyncio
import sys
from server import get_current_weather, get_forecast, get_location

async def test_weather_functions():
    """Test all weather functions with sample data."""
    
    print("🌤️  Testing MCP Weather Server Functions")
    print("=" * 50)
    
    # Test location search
    print("\n1. Testing location search for 'New York'...")
    location_result = await get_location("New York")
    print(f"Result: {location_result[:200]}..." if len(location_result) > 200 else location_result)
    
    # Test current weather (New York coordinates)
    print("\n2. Testing current weather for New York (40.7128, -74.0060)...")
    current_result = await get_current_weather(40.7128, -74.0060)
    print(f"Result: {current_result[:200]}..." if len(current_result) > 200 else current_result)
    
    # Test forecast
    print("\n3. Testing 3-day forecast for New York...")
    forecast_result = await get_forecast(40.7128, -74.0060, 3)
    print(f"Result: {forecast_result[:200]}..." if len(forecast_result) > 200 else forecast_result)
    
    print("\n✅ All tests completed!")

if __name__ == "__main__":
    try:
        asyncio.run(test_weather_functions())
    except KeyboardInterrupt:
        print("\n❌ Tests interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        sys.exit(1)