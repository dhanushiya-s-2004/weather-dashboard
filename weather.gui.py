import tkinter as tk
import requests

def search_weather():
    city = city_entry.get()

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=7f8ee6d35ead608f48eee51cb48ebbf5&units=metric"

    response = requests.get(url)
    data = response.json()
    
    forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid=7f8ee6d35ead608f48eee51cb48ebbf5&units=metric"

    forecast_response = requests.get(forecast_url)

    forecast_data = forecast_response.json()

    if data["cod"] == 200:
        weather = data["weather"][0]["main"]

        if weather == "Clear":
            icon = "☀️"
        elif weather == "Clouds":
            icon = "☁️"
        elif weather == "Rain":
            icon = "🌧️"
        elif weather == "Thunderstorm":
            icon = "⛈️"
        elif weather == "Snow":
            icon = "❄️"
        else:
            icon = "🌤️"
        result.config(
            text=f"City : {data['name']}\n"
                 f"Temperature : {data['main']['temp']} °C\n"
                 f"Humidity : {data['main']['humidity']} %\n"
                 f"Wind Speed : {data['wind']['speed']} m/s\n"
                 f"Weather : {icon} {data['weather'][0]['description']}"
                 )
        forecast_text = "5-Day Forecast\n\n"

        for i in range(0, 40, 8):
            day = forecast_data["list"][i]

            forecast_text += (
                f"{day['dt_txt'][:10]} : "
                f"{day['main']['temp']}°C, "
                f"{day['weather'][0]['description']}\n"
    )

        forecast.config(text=forecast_text)
        
    else:
        result.config(text="City Not Found")
        
window = tk.Tk()

window.title("Weather Dashboard")

window.geometry("500x500")
window.config(bg="lightblue")

label = tk.Label(window, text="Enter City Name", bg="lightblue", font=("Arial", 14, "bold"))
label.pack(pady=10)

city_entry = tk.Entry(window, width=30)
city_entry.pack()

button = tk.Button(window, text="Search", command=search_weather,bg="green", fg="white", font=("Arial", 12, "bold"))
button.pack(pady=10)
result = tk.Label(window, text="", bg="lightblue", font=("Arial", 12),justify="left")
result.pack(pady=20)
forecast = tk.Label(
    window,
    text="",
    bg="lightblue",
    font=("Arial", 10),
    justify="left"
)
forecast.pack(pady=10)

window.mainloop()