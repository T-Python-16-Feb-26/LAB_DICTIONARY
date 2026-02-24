phone_book = {
    "Amal": "0568323222",
    "Mohammed": "0522222232",
    "Khadijah": "0532335983",
    "Abdullah": "0545341144",
    "Rawan": "0545534556",
    "Faisal": "0560664566",
    "Layla": "0567917077"
}

user_input = input("Enter number: ")


if not user_input.isdigit() or len(user_input) != 10:
    print("This is invalid number")

else:
    found = False
    
    for name, number in phone_book.items():
        if number == user_input:
            print(name)
            found = True
            break
    
    if not found:
        print("Sorry, the number is not found")


