def get_number(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please type a number")
            
def count_vowels(word):
    count = 0
    for letter in word.lower():
        if letter in "aeiou":
            count += 1
    return count