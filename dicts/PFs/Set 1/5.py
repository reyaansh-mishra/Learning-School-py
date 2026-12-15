#Write a program to enter names of employees and their salaries
#and store them in a dictionary. Display in a tabular format.

employee_info   = {}

def add_entry(name, salary):
        employee_info[name] = salary


def main():
        n = int(input("Emplayees No: "))
        for i in range(n):
                name    = input("\tName: ")
                salary  = int(input("\tSalary: "))
                print()
                add_entry(name, salary)
        print(employee_info)

main()