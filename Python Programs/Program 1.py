name = input("Enter your name: ")

subject1 = float(input("Enter marks of English: "))
subject2 = float(input("Enter marks of Mathematics: "))
subject3 = float(input("Enter marks of Computer: "))

average = (subject1 + subject2 + subject3) / 3

print("Student Name:", name)
print("Average Marks:", round(average, 2))