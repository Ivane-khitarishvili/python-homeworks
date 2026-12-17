sentence = "Python is an interesting programming language"

print("1. სიგრძე:", len(sentence))

print("2. პირველი 10 სიმბოლო:", sentence[:10])

print("3. ბოლო 10 სიმბოლო:", sentence[-10:])

updated_sentence = sentence.replace("interesting", "powerful")
print("4. შეცვლილი ტექსტი:", updated_sentence)

print("5. დიდი ასოებით:", updated_sentence.upper())

print("6. პატარა ასოებით:", updated_sentence.lower())


name = input("შეიყვანეთ სახელი: ")
surname = input("შეიყვანეთ გვარი: ")
age = int(input("შეიყვანეთ ასაკი: "))
city = input("შეიყვანეთ ქალაქი: ")
favorite_language = input("შეიყვანეთ საყვარელი პროგრამირების ენა: ")
hobby = input("შეიყვანეთ ჰობი: ")

print("\n========== MY PROFILE ==========\n")
print(f"Name: {name} {surname}")
print(f"Age: {age}")
print(f"City: {city}")
print(f"Favorite programming language: {favorite_language}")
print(f"Hobby: {hobby}")