import requests
from pymongo import MongoClient

API_KEY = "your_api_key_here"  # Replace with your OpenWeatherMap API key
cities = ["Delhi", "Mumbai", "Chennai", "Bangalore", "Kolkata"]

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    resp = requests.get(url)
    data = resp.json()

    # Debug print to see raw response
    print(f"API response for {city}: {data}")

    if data.get("cod") != 200:
        return {"city": city, "error": data.get("message", "Unknown error")}

    return {
        "city": city,
        "temp": data["main"]["temp"],
        "condition": data["weather"][0]["description"]
    }

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["weatherDB"]
collection = db["dailyWeatherAPI"]

records = [get_weather(city) for city in cities]
collection.insert_many(records)

print("\nInserted Weather Data:")
for rec in collection.find():
    print(rec)

print("\nCities with Temp > 35°C:")
for rec in collection.find({"temp": {"$gt": 35}}):
    print(rec)
