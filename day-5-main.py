from day_5_helpers import get_number , count_vowels

age = get_number("Enter your age: ")
print("Next year you'll be", age + 1)

word = input("enter a word:")
print("vowels", count_vowels(word))