#Question 3: 
# Calculate Total Marks Create a dictionary containing three subjects and their marks:
#  marks = {"Python": 80,"Java": 75,"HTML": 90 } 
# Use a for loop to calculate and print the total marks.

marks = {"Python": 80,"Java": 75,"HTML": 90 } 
totmarks=0
for mark in marks.values():
    totmarks=totmarks+mark
print("TotalMarks=",totmarks)

