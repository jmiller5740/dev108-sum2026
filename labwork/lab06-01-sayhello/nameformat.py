# This is where you will code your three functions 
# Be sure to write documentation for this module. Refer to your book chapter for instructions on how to do this.
"""
This module contains functions for displaying names
"""
# sayHello() ex: Hello Tony!
def sayHello(First, Last):
    """
    Accepts 2 strings first_name and last_name
    prints a greeting with the first and last name
    """
    print("Hello", First, Last + "!")
    


# fullName() ex: Tony Stark
def fullName(First, Last):
    """
    Accepts 2 strings first_name and last_name
    prints a full name
    """
    print(First, Last)
    

# lastNameFirst() ex: Stark, Tony
def lastNameFirst(First, Last):
    """
    Accepts 2 strings first_name and last_name
    prints a name last name to first
    """
    print(Last + ",", First)

