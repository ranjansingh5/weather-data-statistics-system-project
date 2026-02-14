weather = []

def add_weather():
    day = input("Day: ")
    temp = float(input("Temperature: "))
    rain = float(input("Rainfall (mm): "))

    weather.append({
        "day": day,
        "temp": temp,
        "rain": rain
    })
    print("✅ Data added")

def analyze():
    if not weather:
        print("No data")
        return

    avg_temp = sum(w["temp"] for w in weather) / len(weather)
    total_rain = sum(w["rain"] for w in weather)

    hottest = max(weather, key=lambda x: x["temp"])
    coldest = min(weather, key=lambda x: x["temp"])

    print("\n🌦️ Weather Analysis")
    print("Average Temp:", round(avg_temp, 2))
    print("Total Rainfall:", total_rain)
    print("Hottest Day:", hottest["day"])
    print("Coldest Day:", coldest["day"])

def menu():
    while True:
        print("\n1. Add Weather Data\n2. Analyze\n3. Exit")
        ch = input("Choice: ")
        if ch == "1":
            add_weather()
        elif ch == "2":
            analyze()
        else:
            break

menu()
