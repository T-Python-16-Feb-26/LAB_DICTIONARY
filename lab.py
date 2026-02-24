"""
# LAB_DICTIONARY


## Q1:Build a phone book program that receives the phone number (Use Input to let the user provide the number), 
# and returns the name of the owner. 
You can follow the table below:

| Name    | Number      |
| -------- | ---------- |
| Amal     | 0568323222 |
| Mohammed | 0522222232 |
| Khadijah | 0532335983 |
| Abdullah  | 0545341144 |
| Rawan    | 0545534556 |
| Faisal   | 0560664566 |
| Layla    | 0567917077 |


- If the number exists, print the owner. Otherwise, print "Sorry, the number is not found".
- If the number is less or more than 10 numbers, print "This is invalid number".
- If the number contains letters or symbols, print "This is invalid number".

"""

phone_book = {
    "0568323222": "Amal", 
    "0522222232": "Mohammed",
    "0532335983": "Khadijah",
    "0545341144": "Abdullah",
    "0545534556": "Rawan",
    "0560664566": "Faisal",
    "0567917077": "Layla"
}

def search_phone_book(phone_book:dict, number:str):
    if number in phone_book.keys():
        return phone_book[number]
    return "Sorry, the number is not found"

search_number = input("Please enter the phone number: ")
if len(search_number) == 10 and search_number.isdigit():
    result = search_phone_book(phone_book, search_number)
    print(result)

else:
    print("This is invalid number")



