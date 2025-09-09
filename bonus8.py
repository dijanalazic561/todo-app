
from helpers.parsers import parse, convert
feet_inches=input("Enter feet and inches")
f,i=parse(feet_inches)
result=convert(f,i)
if result<1:
    print("Kid is too small")
else:
    print("Kid is allowed to use slide")
