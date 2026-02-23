

phone_numbers = {
    "Amal" : "0541115412",
    "Mohammed" : "0542225422",
    "Salem" : "0543335431",
    "Lama" : "0544445441",
    "Abdulhafiz" : "0541098964"
    
}

def find_owner(phone_number: str) -> str:
    if len(phone_number) != 10:
        return "This is invalid number"
    elif not phone_number.isdigit():
        return "This is invalid number"
    else:
        for name, number in phone_numbers.items():
            if number == phone_number:
                return name
        return "Sorry, the number is not found"
user_input = input("Enter a phone number(with a zero): ")
print(find_owner(user_input))
