# This is a placeholder for your code. No starter file is provided. 

# Follow the instructions and create comments for the
#  actions your program will perform. 
# Jack Miller
# 7/21/2026
# Sales Chatbot

#Greeting and inquire about pitch

proceed = input("Hello, I'm Hairagorn. \n\nIf you have a moment, I'd like to speak to you about recent scientific breakthroughs regarding hair growth and dermatology.\n(y/n): ")
#pitch begin
if proceed == "y":

#intro
    print("""
For many, balding has become an innevitable fact of life not unlike:
    - Going gray
    - Developing wrinkles
    - Needing glasses
    - Wisdom teeth
    - Bad knees / back
    
Just another one of those things that remind you that
you're not as young as you once were because you're only human
    
Whether it's you, will be you, or its someone you know, balding affects many
          
Well what if balding didn't have to be one of those innevitabilities?
What if it wasn't just up to the genetic lottery and environmental factors?
A lifetime with or without decided by the arbitrating hand of fate.
An unflinching agent of the passing of time
          
Fortunately, science has rapidly developed several different solutions to hair loss, 
bringing autonomy into the picture 
People can decide once and for all if they're ready to let go.
    
    
       
    \tBut I'm not here to talk about any of that.
    
          

Humanity is brimming with conformists. Those who follow the status quo without question
There is no shortage of men looking to bring back a long lost hairline and fullness.
          
But history remembers those who dare to do things differently.
The ones who chart a new path.
Those that baldy go where no one has gone before.
Hairblazers. The bald sheep.
          
What I have is not a product for those scared of change. The idlers.
Those clinging to what once was.
This is for those that embrace it. Not the hairsplitters - The clear headed.
    
Whether the hair is thinning and just has to go,
you never liked what was up there to begin with,
or you just want change
take this and be down to the bare necessities
        
Be barely twenty something and already brutally bald. People will stare.
They may think you're a monk. Wise beyond your years.
Maybe you are
Finally, women have consistent access to something men have participated in time immemorial
Own the girl's night out. Dominate every conversation. Stand out in every picture.  
Baldness is for the people.
    """)
#benefits and ask if they're buying
    isBuyer = input("""\
\nThere are many clear benefits:

    - No bad hair days, no bed head
    - Ready any time, all the time
    - No shampoo or conditioner
    - Never pay for another haircut again
    - No more hair in drains or elsewhere
    - Aerodynamic
    - Waterproof
    - Hat optimised
    - Stand out as the bald sheep
    - Feel with your head like never before
    - Never think about your own hair ever again
\n
-----------------------------------------------------------\n
\t\t      The Bald Pill
          
\t\tHair today. Bald tomorrow.




Would you like to retire your hair follicles today?        
(y/n): 
\
""")
#is buying
    if isBuyer == "y":
# product information
        item_price = 9.99


        print("""================================================
\t\tTHE BALD PILL
===============================================
Price: $9.99 per bottle
One bottle per bald head. Use until desired smoothness.

================================================\n""")

#customer information
        first_name = input("Enter your first name: ")
        last_name = input("Enter your last name: ")
        email = input("Enter your email address: ")
        phone = input("Enter your phone number: ")

#ask quantity
        quantity = int(input("\nHow many bottles would you like to purchase?: "))

#subtotal tax and total
        subtotal = round(item_price * quantity, 2)
        tax = round(subtotal * 0.10, 2)
        total = round(subtotal + tax, 2)

#final total and display receipt
        print(f"""
================================================
\t\tFINAL AMOUNT DUE
================================================
Subtotal:        ${subtotal}
Sales Tax (10%): ${tax}
Total:           ${total}
================================================

================================================
\t\tBALD PILL RECEIPT
================================================
Customer:        {first_name} {last_name}
Email:           {email}
Phone:           {phone}
-----------------------------------------------
Item:            The Bald Pill
Quantity:        {quantity}
Price per item:  $9.99
-----------------------------------------------
Subtotal:        ${subtotal}
Sales Tax:       ${tax}
TOTAL:           ${total}
================================================
      Thank you for choosing Bald Pill!
       Hair today. Bald tomorrow.
================================================
""")

#not buying
    else:
        print("Thanks for listening. I'm here anytime you decide to change your mind.\nThe bald wave does not stop.\nHave a nice day.")

#pitch denied goodbye

else:
    print("Alright. I'm here if you change your mind.\n\n Have a nice day!")