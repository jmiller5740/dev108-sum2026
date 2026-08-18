## Starting file for Exercise 7.1
#import csv
import csv

def get_miles_driven():
    while True:
        miles_driven = float(input("Enter miles driven :     "))                    
        if miles_driven > 0:       
            return miles_driven
        else:
            print("Entry must be greater than zero. Please try again.\n")
            continue
    
def get_gallons_used():
    while True:
        gallons_used = float(input("Enter gallons of gas:     "))                    
        if gallons_used > 0:       
            return gallons_used
        else:
            print("Entry must be greater than zero. Please try again.\n")
            continue

def get_file_trips():
    trips = []
    try:
        with open("mpg_data.csv", "r", newline="") as csv_file:
            reader = csv.reader(csv_file)
            #skips the header miles, gallons used, mpg
            next(reader) 
            for trip in reader:
                miles_driven = float(trip[0])
                gallons_used = float(trip[1])
                mpg = float(trip[2])
                trips.append([miles_driven, gallons_used, mpg])
    except FileNotFoundError:
        #no file cant find file
        pass

    return trips

def read_trips(trips):
    print("Current Trip List:")
    for trip in trips:
        #iterate through each trip and display row by row
        miles_driven, gallons_used, mpg = trip
        print(f"Miles: {miles_driven}     Gals Used: {gallons_used}     MPG: {mpg}")
    #one last print for spacing when done
    print()
           
def main():
    # display a welcome message
    print("The Miles Per Gallon application")
    print()
    #get full list of trips from file
    mpg_data = get_file_trips()
    read_trips(mpg_data)

    more = "y"
    while more.lower() == "y":
        miles_driven = get_miles_driven()
        gallons_used = get_gallons_used()
                                 
        mpg = round((miles_driven / gallons_used), 2)
        print("Miles Per Gallon:\t" + str(mpg))
        print()

        #add data to the csv
        mpg_data.append([miles_driven, gallons_used, mpg])
        
        more = input("More entries? (y or n): ")

        with open("mpg_data.csv", "w", newline="") as trip_file:
            writer = csv.writer(trip_file)
            #write the header because it was skipped at the start, then the old data with added data from new trips
            writer.writerow(["Miles Driven", "Gallons Used", "MPG"])
            writer.writerows(mpg_data)
    
    print("Bye")

if __name__ == "__main__":
    main()

