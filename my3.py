from datetime import datetime

birth_year = int(input("Enter your birthyear:  "))
current_year = datetime.now().year

age = current_year - birth_year
print("Your age is", age)