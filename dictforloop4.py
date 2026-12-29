#Question 4: 
# Find Even and Odd Numbers Create a dictionary containing five numbers as keys
#  and their values as numbers: numbers = 
# {    "a": 10,    "b": 15,    "c": 20,    "d": 7,    "e": 8 } 
# Use a for loop to check each number and print whether it is Even or Odd.

numbers={"a": 10,"b": 15,"c": 20,"d": 7,"e": 8 } 
for key,value in numbers.items():
    if value%2==0:
        print("even=",value)
    else:
        print("odd=",value)