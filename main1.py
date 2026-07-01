# STEP-1
classmates = ["Aarav", "Priya", "Rahul", "Sneha", "Dev"]
print("Class list:", classmates)
# STEP-2
print("Total students:", len(classmates))
print("Firts student:", classmates[0])
print("Last student:", classmates[-1])
print("First three:", classmates[:3])
# STEP-3
classmates.append("Meera")
print("After adding Meera:", classmates)
classmates.remove("Dev")
print("After removing Dev:", classmates)
classmates.sort()
print("Sorted alphebetically:", classmates)
classmates.reverse()
print("Reversed:", classmates)
# STEP-4
teacher = {"name": "Mr.Sharma", "subject": "Python", "experience": 5}
print("Teacher profile:", teacher)
# STEP-5
print("Subject:", teacher["subject"])
print("Experience:", teacher.get("experience", "Not found"))
teacher["experience"] = 6
teacher["email"] = "sharma@school.com"
teacher.pop("experience")
print("Updated teacher profile:", teacher)
