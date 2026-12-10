import csv 

name = input("enter your name: ")
house = input("where is your house: ")

with open("students.csv" , "a") as file :
    writer = csv.writer(file)
    writer.writerow([name,house])