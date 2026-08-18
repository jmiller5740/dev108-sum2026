# starting file for Exercise 3-2

# be sure to follow along with my video demonstration video in our Canvas assignment instructions if you need help

# display a welcome message
print("The Test Scores application")
print()
print("Enter test scores")
print("Enter 'end' to finish adding test scores.")
print()
print("======================")


more_tests = "wumbo"

#main loop for repeated sets of test scores
while more_tests != "n":

    # initialize variables
    counter = 0
    score_total = 0
    test_score = 0
    more_tests = "wumbo"
# gather scores and make sure they're valid. Check if the user is done adding scores.
    while test_score != "end":
        test_score = input("Enter test score: ")
        if test_score == "end":
            break
        else:
            test_score = float(test_score)
            if test_score >= 0 and test_score <= 100:
                score_total += test_score
                counter += 1
            else:
                print("Test score must be from 0 through 100. Score discarded. Try again.")

# calculate average score
    average_score = round(score_total / counter)
                
# format and display the result
    print("======================\n")
    print("Total Score:", score_total,
          "\nAverage Score:", average_score,
          "\nNumber of Scores:", counter)

    #ask about more tests and check for valid input
    while more_tests != "n" and more_tests != "y":
        more_tests = input("\nEnter another set of test scores (y/n)?")
        if more_tests == "y":
            print()
        
print()
print("Bye")
