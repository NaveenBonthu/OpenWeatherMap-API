import requests
import pandas as pd
from datetime import datetime
import json
import os

class WeatherDataCollector:
    def __init__(self, api_key, city="London", country_code="UK"):
        """
        Initialize the WeatherDataCollector with API key and location
        
        Args:
            api_key (str): Your OpenWeatherMap API key
            city (str): City name (default: London)
            country_code (str): Country code (default: UK)
        """
        self.api_key = api_key
        self.city = city
        self.country_code = country_code
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        
    def get_weather_data(self):
        """
        Fetch current weather data from OpenWeatherMap API
        
        Returns:
            dict: Weather data or None if request fails
        """
        try:
            # Construct the API request URL
            url = f"{self.base_url}?q={self.city},{self.country_code}&appid={self.api_key}&units=metric"
            
            # Make API request
            response = requests.get(url)
            response.raise_for_status()  # Raise exception for bad status codes
            
            # Parse JSON response
            data = response.json()
            
            # Extract relevant information
            weather_info = {
                'city': data['name'],
                'country': data['sys']['country'],
                'timestamp': datetime.fromtimestamp(data['dt']).strftime('%Y-%m-%d %H:%M:%S'),
                'temperature': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'temp_min': data['main']['temp_min'],
                'temp_max': data['main']['temp_max'],
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'weather': data['weather'][0]['main'],
                'weather_description': data['weather'][0]['description'],
                'wind_speed': data['wind']['speed'],
                'wind_deg': data['wind'].get('deg', 'N/A'),
                'cloudiness': data['clouds']['all'],
                'visibility': data.get('visibility', 'N/A'),
                'sunrise': datetime.fromtimestamp(data['sys']['sunrise']).strftime('%H:%M:%S'),
                'sunset': datetime.fromtimestamp(data['sys']['sunset']).strftime('%H:%M:%S')
            }
            
            print(f"Weather data successfully fetched for {weather_info['city']}, {weather_info['country']}")
            return weather_info
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching weather data: {e}")
            return None
        except (KeyError, json.JSONDecodeError) as e:
            print(f"Error parsing weather data: {e}")
            return None
    
    def save_to_csv(self, weather_data, filename="weather_data.csv"):
        """
        Save weather data to CSV file
        
        Args:
            weather_data (dict): Weather data to save
            filename (str): Name of the CSV file
        """
        if not weather_data:
            print("No data to save!")
            return
        
        try:
            # Create DataFrame from weather data
            df = pd.DataFrame([weather_data])
            
            # Check if file exists to append or create new
            if os.path.exists(filename):
                # Append to existing file
                existing_df = pd.read_csv(filename)
                df = pd.concat([existing_df, df], ignore_index=True)
                mode = 'a'
                header = False
                print(f"Appending data to existing file: {filename}")
            else:
                mode = 'w'
                header = True
                print(f"Creating new file: {filename}")
            
            # Save to CSV
            df.to_csv(filename, index=False, mode=mode, header=header)
            print(f"Weather data successfully saved to {filename}")
            
            # Display the saved data
            print("\nLatest Weather Data:")
            print("-" * 50)
            for key, value in weather_data.items():
                print(f"{key.replace('_', ' ').title()}: {value}")
            
        except Exception as e:
            print(f"Error saving to CSV: {e}")

def main():
    """
    Main function to run the weather data collection
    """
    print("=" * 60)
    print("WEATHER DATA COLLECTOR")
    print("=" * 60)
    
    # Replace with your actual API key
    API_KEY = "8f568588c3bf0a3a28891a86797ccc59"  # ⚠️ Replace this with your actual API key
    
    # Configuration
    CITY = input("Enter city name (press Enter for London): ") or "London"
    COUNTRY_CODE = input("Enter country code (press Enter for UK): ") or "UK"
    CSV_FILENAME = "weather_data.csv"
    
    # Initialize collector
    collector = WeatherDataCollector(api_key=API_KEY, city=CITY, country_code=COUNTRY_CODE)
    
    # Get weather data
    print(f"\nFetching weather data for {CITY}, {COUNTRY_CODE}...")
    weather_data = collector.get_weather_data()
    
    # Save to CSV
    if weather_data:
        collector.save_to_csv(weather_data, CSV_FILENAME)
    
    print("\n" + "=" * 60)
    print("Weather collection completed!")
    print("=" * 60)

if __name__ == "__main__":
    main()