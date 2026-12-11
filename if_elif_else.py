year = int(input("Enter Year : "))

if year % 400 == 0:
    print(year, "Is Leap Year")
elif year % 100 == 0:
    print(year, "Is Not Leap Year")
elif year % 4 == 0:
    print(year, "Is Leap Year")
else:
    print(year, "Is Not Leap Year") 
