print("welcome")

sentence = input("enter sentence: ")

for char in sentence:
    if char.lower() not in "aeiou":
        print(char , end = "")
print()