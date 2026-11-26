print("welcome to the nutritions fact")

fruits = {
    "apple":130,
    "avocado":50,
    "banana":110,
    "cantaloupe":50,
    "grapefruit":60,
    "grapes":90,
    "honeydew":40,
    "lemon":40
}

name = input("enter fruit name: ").lower()

if name in fruits:

    print("Calories:", fruits[name])    
else:
    print("sorry this fruit caleries is not availabel right know .")
 