print("=== Student Grade Calculator ===")

name = input("Enter Student Name: ")

m1 = int(input("Enter Marks in Subject 1: "))
m2 = int(input("Enter Marks in Subject 2: "))
m3 = int(input("Enter Marks in Subject 3: "))

total = m1 + m2 + m3
average = total / 3

print("\n----- Result -----")
print("Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A+")
elif average >= 75:
    print("Grade: A")
elif average >= 60:
    print("Grade: B")
elif average >= 40:
    print("Grade: C")
else:
    print("Grade: Fail")
    
