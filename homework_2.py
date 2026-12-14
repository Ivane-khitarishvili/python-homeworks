##a = int(input("შეიყვანეთ პირველი კათეტი: "))
##b = int(input("შეიყვანეთ მეორე კათეტი: "))

##hypotenuse = (a**2 + b**2)**0.5
##area = (a * b) / 2

##print("ჰიპოთენუზა:", hypotenuse)
##print("ფართობი:", area)

total_seconds = int(input("შეიყვანეთ წამების რაოდენობა: "))

hours = total_seconds // 3600
remaining = total_seconds % 3600

minutes = remaining // 60
seconds = remaining % 60

print(f"{total_seconds} წამი არის {hours} საათი, {minutes} წუთი, {seconds} წამი")