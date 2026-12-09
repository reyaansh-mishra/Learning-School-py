'''Write a program to convert a number entered by the user into its corresponding number in words.
For example : if the input is 876 then the output should be 'Eight Seven Six'
Use user defined functions'''

nums_to_words = {
        0: "zero",
        1: "one",
        2: "two",
        3: "three",
        4: "four",
        5: "five",
        6: "six",
        7: "seven",
        8: "eight",
        9: "nine",
};

def give_word_for_num(n: int) -> str | None:
        return nums_to_words.get(n)

def main() -> None:
        n: str = input("Num: ") # Because why not?

        for i in n:
                print(give_word_for_num(int(i)), end=" ")

main()