import requests
import json
import os

HISTORY_FILE = "weather_history.json"
API_KEY = "bf21afb5df3c1c14e26b67528776b23e"  # Replace with your OpenWeatherMap API key

class WeatherDashboard:
    def __init__(self, filename=HISTORY_FILE):
        self.filename = filename
        self.history = self.load_history()

    def load_history(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                return json.load(f)
        return []

    def save_history(self):
        with open(self.filename, "w") as f:
            json.dump(self.history, f, indent=4)

    def fetch_weather(self, city):
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            weather = {
                "city": city,
                "temp": data["main"]["temp"],
                "description": data["weather"][0]["description"]
            }
            self.history.append(weather)
            self.save_history()
            print(f"Weather in {city}: {weather['temp']}°C, {weather['description']}")
        else:
            print("City not found or API error.")

    def show_history(self):
        if not self.history:
            print("No history found.")
            return
        for entry in self.history:
            print(f"{entry['city']}: {entry['temp']}°C, {entry['description']}")

def weather_menu():
    dash = WeatherDashboard()
    while True:
        print("\nWeather Dashboard Menu:")
        print("1. Search Weather by City")
        print("2. Show History")
        print("3. Exit")
        
        choice = input("Enter choice: ")
        if choice == "1":
            city = input("Enter city: ")
            dash.fetch_weather(city)
        elif choice == "2":
            dash.show_history()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    weather_menu()
