# starting file for lab 6
#import the module
import nameformat as namefuncs
#get name
first_name = input("Please enter your first name: ")
last_name = input("Please enter your last name: ")
print("\n Welcome!")
choice = 0
#loop for menu
while choice != 5:
    #print menu 
    print("""
+----------------------+
          MENU
1. Say Greeting
2. Full Name
3. Last Name First Name
4. Documentation
5. Exit

+----------------------+
""")
    #get menu choice
    choice = int(input("Please enter a valid input 1-5: "))
    #run the choice
    print()
    if choice == 1:
        namefuncs.sayHello(first_name, last_name)
    
        input("\n\nPress Enter to continue")
    elif choice == 2:
            namefuncs.fullName(first_name, last_name)
            input("\n\nPress Enter to continue")
    elif choice == 3:
            namefuncs.lastNameFirst(first_name, last_name)
            input("\n\nPress Enter to continue")
    elif choice == 4:
          help(namefuncs)
    elif choice == 5:
          print("Bye")
          exit
          
