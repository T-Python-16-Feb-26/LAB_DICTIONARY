phone_book = {
    "0568323222":"Amal",
    "0522222232":"Mohammed",
    "0532335983":"Khadijah",
    "0545341144":"Abdullah",
    "0545534556":"Rawan",
    "0560664566":"Faisal",
    "0567917077":"Layla"
}

number = input("Enter phone number:")

if not number.isdigit():
    print ("This is invalid number")
elif len(number) != 10:
    print ("This is invalid number")
else:
    if number in phone_book:
        print (phone_book[number])
    else:
        print("sorry, the number is not found ")