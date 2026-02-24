phone_book = {
    "Amal": "0568323222",
    "Mohammed": "0522222232",
    "Khadijah": "0532335983",
    "Abdullah": "0545341144",
    "Rawan": "0545534556",
    "Faisal": "0560664566",
    "Layla": "0567917077"
}
user_input=input("Enter number")
if len(user_input)>10 :
 print("This is invalid number")
elif  not user_input.isdigit():
 print("This is invalid number")
else:
 for user_name,user_phone in phone_book.items():
    if user_phone==user_input:
        print(user_name)
        break
 else:
    print("Sorry, the number is not found")
