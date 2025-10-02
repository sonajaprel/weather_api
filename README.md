🌦 Weather App (Python + OpenWeatherMap API)

A simple Python script that fetches and displays current weather information for any city using the OpenWeatherMap API
.

🚀 Features

Fetches real-time weather data

Displays:

Temperature (°C)

Feels like temperature

Humidity (%)

Weather condition (e.g., clear sky, rain)

Error handling for invalid cities and API issues

📂 Project Structure
weather_app/
│
├── weather.py     # Main script
├── README.md      # Project documentation

⚙️ Requirements

Python 3.x

requests library

Install dependencies:

pip install requests

🔑 Setup

Sign up at OpenWeatherMap
.

Go to API Keys
 and generate a new key.

Replace the placeholder in weather.py with your key:

API_KEY = "YOUR_API_KEY_HERE"

▶️ Usage

Run the script:

python weather.py


Enter a city name when prompted:

Enter city name: London


Sample Output:

Weather Report for London:
Temperature: 16°C
Feels
