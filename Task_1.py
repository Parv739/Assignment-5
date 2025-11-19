# Task 1: Create a Dictionary of Student Marks

dictionary = {"Parv" : 75, "Rohit" : 80, "Keshav" : 95, "Aryan" : 65, "Ishaan" : 50}
user_input = input("Enter the name of the student : ")
if user_input in dictionary:
    print(f"{user_input}\' marks : {dictionary[user_input]}")
else:
    print("Name not found")