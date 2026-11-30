import inflect

p = inflect.engine()

names = []

while True:
    name = input("input: ")
    try:
        names.append(name)
    except EOFError:
        print("invalid input")
        break

p.join(names)