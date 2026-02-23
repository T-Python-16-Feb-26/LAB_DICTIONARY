phone_book= {
"0534534216":"fatimah",
 "0591817302":"sharifah",
 "0534345629":"sara",
 "0553349870":"mohammed",
 "0599988773":"ahmed",
 "0588332193":"ali",
 "0543215678":"mohanad"}
user_input= input("Enter phone number:")
if not user_input.isdigit():
    print("this is invaild number")
elif  len(user_input) != 10:
    print("this is invaild number")
elif user_input in phone_book:
    print(phone_book[user_input])
else:
    print("sorry the number is not found")