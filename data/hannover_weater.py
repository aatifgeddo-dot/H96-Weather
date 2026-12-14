
# H96-Weather - Hanover Weekly Weather Data Analysis
weather_data = [
    {"day": "Mon", "temp_c": 8, "humidity": 75, "condition": "Cloudy"},
    {"day": "Tue", "temp_c": 10, "humidity": 68, "condition": "Partly Sunny"},
    {"day": "Wed", "temp_c": 6, "humidity": 85, "condition": "Rain"},
    {"day": "Thu", "temp_c": 9, "humidity": 70, "condition": "Sunny"}
]

avg_temp = sum(d["temp_c"] for d in weather_data) / len(weather_data)
max_temp = max(d["temp_c"] for d in weather_data)

print(f"Average Temperature in Hanover: {avg_temp:.1f} °C")
print(f"Highest Temperature Recorded: {max_temp} °C")

