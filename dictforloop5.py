#Question 5: Separate Even and Odd Numbers Create a dictionary containing five 
# student names as keys and their ages as values. Use a for loop to: 
# • Print the names and ages of students with even ages. • Print the names and 
# ages of students with odd ages.

students = {"Anu":28,"Ravi":25,"Ahmed":35,"Muhammed":32,"Rani":30}
print("Even Students--")
for name,age in students.items():
    if age%2==0:
        print("name=",name,"Age=",age)
print("Odd Students--")
for name,age in students.items():
    if age%2==1:
        print("name=",name,"Age=",age)