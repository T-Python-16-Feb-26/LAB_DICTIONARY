weather_data = {}

# add data
def add_city():
    city = input("Enter city name: ")
    date = input("Enter date (YYYY-MM-DD): ")
    temp = input("Enter temperature: ")
    humidity = input("Enter humidity: ")
    condition = input("Enter condition: ")

    # create nested dictionary
    weather_data[city] = {
        "date": date,
        "temperature": temp,
        "humidity": humidity,
        "condition": condition
    }

    print("Data added successfully!\n")


# show city weather
def show_city():
    city = input("Enter city to view: ")

    if city in weather_data:
        info = weather_data[city]
        print("City:", city)
        print("Date:", info["date"])
        print("Temperature:", info["temperature"])
        print("Humidity:", info["humidity"])
        print("Condition:", info["condition"])
    else:
        print("City not found!")


# delete city
def delete_city():
    city = input("Enter city to delete: ")

    if city in weather_data:
        del weather_data[city]
        print("Deleted successfully!")
    else:
        print("City not found!")


# menu
while True:
    print("\n1- Add city")
    print("2- Show city")
    print("3- Delete city")
    print("4- Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_city()
    elif choice == "2":
        show_city()
    elif choice == "3":
        delete_city()
    elif choice == "4":
        break