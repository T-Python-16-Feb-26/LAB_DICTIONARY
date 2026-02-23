weather_data ={}
def add_or_update():
    city = input("enter city name: ")
    data = input("enter data (YYY-MM-DD): ")
    temeprature=input("enter temperature: ")
    humidity=input("enter humidity: ")
    condition=input("enter weather condition: ")
    if city not in weather_data:
        weather_data[city]={}
        weather_data[city][data] = {
            "temperature": temeprature,
            "humidity": humidity,
            "condition": condition
        }
        print("data added or updated successfully")

def show_city():
            city=input("enter city name:")
            if city in weather_data:
                print("weather data for",city)
                for data,info in weather_data[city].items():
                    print("date: ,data")
                    print("temperature:",info ["temperature"])
                    print("humidity",info["humidity"])
                    print("condition:",info["condition"])
                    print("----")
            else:
                    print("city not found")
def delete_data():
                        city=input("entecord not found")
while True:
        print("\n1.Add or update weather data")
        print("2.show city weather data")
        print("3.delete weather data")
        print("4.Exit")

        choice = input("choose an option: ")
        if choice == "1":
             add_or_update()
        elif choice =="2":
            show_city()
        elif choice=="3":
            delete_data()
        elif choice =="4":
            print("program ended")
            break
else:
            print("invaild choice")
                                    