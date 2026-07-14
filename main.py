import requests

API_KEY = "7f8ee6d35ead608f48eee51cb48ebbf5"

city = input("Enter City Name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)

data = response.json()
if data["cod"]==200:
    with open("history.txt", "a") as file:
        file.write(city + "\n")
    print("------ Weather Report ------")
    print("City :", data["name"])
    print("Temperature :", data["main"]["temp"], "°C")
    print("Humidity :", data["main"]["humidity"], "%")
    print("Wind Speed :", data["wind"]["speed"], "m/s")
    print("Weather :", data["weather"][0]["description"])
    
    forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"

    forecast_response = requests.get(forecast_url)

    forecast_data = forecast_response.json()
    print("\n===== 5-Day Forecast =====")
    for i in range(0, 40, 8):
        day = forecast_data["list"][i]

        print("Date :", day["dt_txt"])
        print("Temperature :", day["main"]["temp"], "°C")
        print("Weather :", day["weather"][0]["description"])
        print("----------------------------")
        
        

else:
    print("City not found!")
