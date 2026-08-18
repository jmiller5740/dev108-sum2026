# Instructions for Exercise 2.2

# Modify the Test Scores program so that it saves the three scores input into variables named score1, score2, and score 3. Then, add these scores to the total_score variable, instead of adding the entries to the total_score variable without ever saving them.

# Starting Code for Exercise 2.2

# display a welcome message
print("The Test Scores program")
print()
print("Enter 3 test scores")
print("======================")

# get scores from the user

score_1 = int(input("Enter test score: "))
score_2 = int(input("Enter test score: "))
score_3 = int(input("Enter test score: "))

total_score = score_1 + score_2 + score_3
# calculate average score
average_score = round(total_score / 3)
             
# format and display the result
print("======================")
print("Your Scores: ", score_1, " ", score_2, " ", score_3, " ")
print("Total Score:  ", total_score,
      "\nAverage Score:", average_score)
print()
print("Bye")
