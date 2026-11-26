name = input("camelCase: ")

for char in name:
    if char.isupper():
        print("_"+char.lower(),end="")
    else:
        print(char, end="")
print()