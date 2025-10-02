import requests

def get_weather(city):
    API_KEY = "bbcc5d439757651c8c4b82efc168ce67"   # Your API key
    BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

    try:
        url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            main = data['main']
            weather = data['weather'][0]

            print(f"\nWeather Report for {city.capitalize()}:")
            print(f"Temperature: {main['temp']}°C")
            print(f"Feels Like: {main['feels_like']}°C")
            print(f"Humidity: {main['humidity']}%")
            print(f"Weather: {weather['description'].capitalize()}")
        else:
            print("❌ Error:", response.json())   # Show actual error

    except Exception as e:
        print("⚠️ An error occurred:", e)


if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)
