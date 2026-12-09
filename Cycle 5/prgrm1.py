import calendar as c
year=int(input("Enter the year: "))
if(c.isleap(year)):
	print(year," is a leap year")
else:
	print(year," is not leap year")
