weather_data = {}

def add_weather():  #داله لاضافه الطقس
    city = input("Enter city name:")
    date = input("Enter date: ")
    temp = input("Enter temperature: ")
    humidity = input("Enter humidity: ")
    condition = input ("Enter weather condition:")

    if city not in weather_data:
        weather_data[city] = {}

    weather_data[city][date] = {
        "temprature": temp,
        "humidity" : humidity,
        "condition" : condition
    }

    print("Data added successfully\n")

def search_city(): # داله لاضافه مدينه
        city = input("Enter city to search: ")
        if city in weather_data:
            for date, info in weather_data[city].items():
                print ("Date:", date)
                print ("Temprarture: ", info["temperature"])
                print ("Humidity: ", info["humididty"])
                print ("condition: ", info["condition"])
        else:
            print ("city not found\n")

def update_weather(): #داله لتعديل الطقس
        city = input("Enter city: ")
        date = input("Enter date: ")
        
        if city in weather_data and date in weather_data[city]:
             temperature = input("New Temprature: ")
             humidity = input("New humidity: ")
             condition = input("New condition: ")

             weather_data[city][date] = {
               "Temprature": temperature,
               "humidity": humidity,
               "condition": condition        
             }   
             print ("updated sucessfuly\n")
        else:
             print("data not found")

def delet_weather(): #داله لتعديل الطقس
     city = input("Enter city: ")
     date = input("Enter date: ")

     if city in weather_data and date in weather_data[city]:
          del weather_data[city][date]
          print ("deleted succesfully \n") 
     else:
          print ("Data not found\n")

    
while True:
        print ("1. add weather data")
        print ("2. search by city")
        print ("3. update weather")
        print ("4. delete weather")
        print ("5. exit")
        
        choice = input ("choose: ")

        if choice == "1":
            add_weather()
        elif choice == "2":
            search_city()
        elif choice == "3":
             update_weather()
        elif choice == "4":
             delet_weather()
        elif choice == "5":
            break
        else:
            print ("Invalid choice\n")
         