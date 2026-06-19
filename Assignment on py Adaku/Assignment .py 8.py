# Exercise 8: The Vowel DNA Test 

name = "Ejiofor Adaku Princess"
mother = "Ejiofor Ihuaku"
street = "Ohobo Afara Umuahia"

data = name + mother + street

letters_only = ""

for character in data:
    if character != " ":
        letters_only += character.lower()


total_characters = len(letters_only)

unique_letters = set(letters_only)

vowels = "aeiou"
vowel_count = 0

for letter in letters_only:
    if letter in vowels:
        vowel_count += 1

vowel_percentage = (vowel_count / total_characters) * 100


most_repeated = ""
highest_count = 0

for letter in unique_letters:
    count = 0

    for character in letters_only:
        if character == letter:
            count += 1

    if count > highest_count:
        highest_count = count
        most_repeated = letter


contains_all_vowels = True

for vowel in vowels:
    if vowel not in unique_letters:
        contains_all_vowels = False


print("Total characters:", total_characters)
print("Unique letters:", unique_letters)
print("Vowel percentage:", vowel_percentage)
print("Most repeated letter:", most_repeated)
print("Contains all vowels:", contains_all_vowels)