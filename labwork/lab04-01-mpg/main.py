# Starting file for Exercise 3-1

# display a welcome message
print("The Miles Per Gallon application")
print()
another_trip = "wumbo"
# get input from the user and check they are correct
while another_trip != "n":
    while True:
        miles_driven = float(input("Enter miles driven:  "))
        if miles_driven <= 0:
            print("Miles driven must be greater than zero. Please try again.")
        else:
            break
    while True:
        gallons_used = float(input("Enter gallons of gas used:  "))
        if gallons_used <= 0:
            print("Gallons used must be greater than zero. Please try again.")
        else:
            break
    while True:
        gallon_cost = float(input("Enter cost per gallon: "))
        if gallon_cost <= 0:
            print("Cost per gallon must be greater than zero. Please try again.")
        else:
            break

    # inputs must be good
    # calculate and display miles per gallon
    mpg = round((miles_driven / gallons_used), 2)
    total_gas = round((gallons_used * gallon_cost), 2)
    cpm = round((total_gas / miles_driven), 2)

    print()
    print("Miles Per Gallon:          ", mpg)
    print("Total Gas Cost:            ", total_gas)
    print("Cost Per Mile:             ", cpm)

    # do another trip?
    while True:
        print()
        another_trip = str(input("Get entries for another trip (y/n)? "))
        if(another_trip != "y" and another_trip != "n"):
            print("Please enter y or n. Try again." )

        else:
            if another_trip == "y":
                print()
            break
    




print()
print("Bye")

