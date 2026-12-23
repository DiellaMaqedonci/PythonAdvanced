grade = 5.0
test = 92

if grade >= 3.5:
    if 50 <= test <= 65:
        print("You earned HALF a Scholarship to your Favourite University!")
    elif test > 65:
        print("You earned a FULL Scholarship to your Favourite University!")
    else:
        print("You earned NO Scholarship! Sorry.")
else:
    print("You earned NO Scholarship! Sorry.")