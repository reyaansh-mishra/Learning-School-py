'''Write a program to take in the roll number, name and percentage of marks for n students of Class X.
Write user defined functions to:

accept details of the n students (n is the number of students)
search details of a particular student on the basis of roll number and display result
display the result of all the students
find the topper amongst them'''

n = int(input("No of Students: "))
std_info = {}   # FORMAT -> NAME:ROLL_NO

for i in range(n):
        std_info[input("Name: ")] = input("Roll Number: ")
        
print(std_info)
