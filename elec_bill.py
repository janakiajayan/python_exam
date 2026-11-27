try:
    units=float(input("Enter number of units:"))
    if units<0:
        raise ValueError("Negative units are not allowed")
except ValueError as e:
    print("Invalid Input",e)
else:
    if units<=100:
        bill=units*5
    elif units<200:
        bill=500+(units-100)*7
    else:
        bill=1200+(units-200)*10
    print("Electricity bill=Rs.",bill)
finally:
    print("Thank you!")