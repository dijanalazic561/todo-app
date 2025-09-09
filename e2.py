import csv
with open("weather.csv", "r")as file:
    data=list(csv.reader(file))
city=input("Entre a city")
for row in data:
    if not row:
        continue
    if row [0] == city:
        print(row[1])


