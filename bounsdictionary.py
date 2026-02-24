weather_data = {}

def add_data():
    city = input("City: ")
    date = input("Date: ")
    temp = input("Temperature: ")
    humidity = input("Humidity: ")
    condition = input("Condition: ")

    if city not in weather_data:
        weather_data[city] = {}

    weather_data[city][date] = {
        "temperature": temp,
        "humidity": humidity,
        "condition": condition
    }


def query_city():
    city = input("Search city: ")

    if city in weather_data:
        for date in weather_data[city]:
            print(date, weather_data[city][date])
    else:
        print("City not found")


def update_data():
    city = input("City: ")
    date = input("Date: ")

    if city in weather_data and date in weather_data[city]:
        weather_data[city][date]["temperature"] = input("New temp: ")
        weather_data[city][date]["humidity"] = input("New humidity: ")
        weather_data[city][date]["condition"] = input("New condition: ")
    else:
        print("Not found")


def delete_data():
    city = input("City: ")
    date = input("Date: ")

    if city in weather_data and date in weather_data[city]:
        del weather_data[city][date]
    else:
        print("Not found")

add_data()
query_city()
update_data()
delete_data()
