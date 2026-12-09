'''WAP to create a dictionary whose keys are month names and values are
the corresponding number of days.
Task1: Ask the user to enter the month name and use the dictionary to tell
how many days are there in the month.
Task2: Print out all the keys in alphabetical order
Task3: Print out all the months with 31 days
Task4: Print out the key value pairs sorted by the number of days in each month.'''

months = {
        "jan"         : 31,
        "feb"         : 28,
        "march"       : 31,
        "april"       : 30,
        "may"         : 31,
        "june"        : 30,
        "july"        : 31,
        "aug"         : 31,
        "sep"         : 30,
        "oct"         : 31,
        "nov"         : 30,
        "dec"         : 31
}

def get_days_for_month(n: str) -> int | None:
        return months.get(n.lower())

def get_with_days_31() -> int:
        num = 0
        for i in months:
                if (months.get(i) == 31):
                        num+=1
                        print(i)
        return num

def print_sorted_days() -> None:
        print(sorted(months.items(), key=lambda x: x[1]))


print_sorted_days()