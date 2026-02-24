weather_data = {}

def add_data():
    city = input("City: ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()
    temp = input("Temperature: ").strip()
    humidity = input("Humidity (0-100): ").strip()
    condition = input("Condition (sunny/rainy/...): ").strip().lower()

    if city == "" or condition == "":
        print("Invalid input.")
        return
    
    if not (len(date) == 10 and date[4] == "-" and date[7] == "-"
            and date[:4].isdigit() and date[5:7].isdigit() and date[8:].isdigit()):
        print("Invalid date format.")
        return

    month = int(date[5:7])
    day = int(date[8:])
    if month < 1 or month > 12 or day < 1 or day > 31:
        print("Invalid date values.")
        return

    try:
        temp = float(temp)
    except:
        print("Invalid temperature")
        return

    if not humidity.isdigit():
        print("Invalid humidity.")
        return

    humidity = int(humidity)
    if humidity < 0 or humidity > 100:
        print("Invalid humidity range.")
        return

    if city not in weather_data:
        weather_data[city] = {}

    weather_data[city][date] = {"temp": temp, "humidity": humidity, "condition": condition}
    print("Saved successfully!")


def query_city():
    city = input("Enter city to search: ").strip()

    if city not in weather_data or len(weather_data[city]) == 0:
        print("No data for this city.")
        return

    print(f"\nWeather data for {city}:")
    for date, details in weather_data[city].items():
        print(f"{date} \n temperature: {details['temp']} \n Humidity: {details['humidity']} \n Condition: {details['condition']}")


def update_data():
    city = input("City: ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()

    if city == "":
        print("Invalid city.")
        return


    if not (len(date) == 10 and date[4] == "-" and date[7] == "-"
            and date[:4].isdigit() and date[5:7].isdigit() and date[8:].isdigit()):
        print("Invalid date format.")
        return

    month = int(date[5:7])
    day = int(date[8:])
    if month < 1 or month > 12 or day < 1 or day > 31:
        print("Invalid date values.")
        return

    if city not in weather_data or date not in weather_data[city]:
        print("No data found ")
        return

    temp = input("New Temperature: ").strip()
    humidity = input("New Humidity (0-100): ").strip()
    condition = input("New Condition: ").strip().lower()

    if condition == "":
        print("Invalid condition.")
        return

    try:
        temp = float(temp)
    except:
        print("Invalid temperature.")
        return

    if not humidity.isdigit():
        print("Invalid humidity.")
        return

    humidity = int(humidity)
    if humidity < 0 or humidity > 100:
        print("Invalid humidity range.")
        return

    weather_data[city][date] = {"temp": temp, "humidity": humidity, "condition": condition}
    print("The update was successful")


def delete_data():
    city = input("City: ").strip()
    date = input("Date (YYYY-MM-DD): ").strip()

    if city == "":
        print("Invalid city.")
        return


    if not (len(date) == 10 and date[4] == "-" and date[7] == "-"
            and date[:4].isdigit() and date[5:7].isdigit() and date[8:].isdigit()):
        print("Invalid date format.")
        return

    month = int(date[5:7])
    day = int(date[8:])
    if month < 1 or month > 12 or day < 1 or day > 31:
        print("Invalid date values.")
        return

    if city not in weather_data or date not in weather_data[city]:
        print("No data found")
        return

    del weather_data[city][date]

    if len(weather_data[city]) == 0:
        del weather_data[city]

    print("Successfully deleted")


while True:
    print("\n1) Add weather data")
    print("2) search by city")
    print("3) Update weather data")
    print("4) Delete weather data")
    print("5) Exit")

    choice = input("Please select the service: ").strip()

    if choice == "1":
        add_data()
    elif choice == "2":
        query_city()
    elif choice == "3":
        update_data()
    elif choice == "4":
        delete_data()
    elif choice == "5":
        break
    else:
        print("Invalid choice.")