phone_book = {
    "0568323222": "Amal",
    "0522222232": "Mohammed",
    "0532335983": "Khadijah",
    "0545341144": "Abdullah",
    "0545534556": "Rawan",
    "0560664566": "Faisal",
    "0567917077": "Layla",
}

number = input("Enter a phone number (10 digits): ").strip()

# 1) validate length
if len(number) != 10:
    print("This is invalid number")
# 2) validate digits only
elif not number.isdigit():
    print("This is invalid number")
else:
    # search
    owner = phone_book.get(number)
    if owner is None:
        print("Sorry, the number is not found")
    else:
        print(owner)
