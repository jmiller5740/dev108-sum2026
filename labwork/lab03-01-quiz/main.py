# Create a simple 5 question math or multiple choice quiz following the instructions provided

#title

print("WELCOME TO THE SUPER DUPER PYTHON QUIZ OF DOOM")
print("+--------------------------------------------+")
print()

#start

begin_quiz = input("Are you up to the challenge of taking this quiz? (yes/no): ")

#no quiz

if begin_quiz == "no":
    print("You must be scared.")
    print("Goodbye")
    exit    


if begin_quiz == "yes":
    #yes quiz - initialize
    
    score = 0

    #questions and scoring
    #1
    print("+--------------------------------------------+")
    print()
    print("QUESTION 1:")
    print()
    print("What will the following code output?")
    print()
    print("print(\"Hello\" + \"World\")")
    print()
    print("A. Hello World")
    print("B. HelloWorld")
    print("C. Hello + World")
    print("D. Error: cannot add strings")
    print()
    answer = input("Please enter your answer (a/b/c/d): ")
    #check answer

    if answer == "b":
        print("Correct! +1 point. We're just warming up")
        score += 1
    else:
        print("Incorrect! That was the easy one. Maybe you should just give up.")
        print()
    print("Score = ", score, "out of 1")
    # next question
    
    #question 2
    print("+--------------------------------------------+")
    print()
    print("QUESTION 2:")
    print()
    print("Which of the following is NOT a valid variable name in Python?")
    print()
    print("A. total_score")
    print("B. my_variable2")
    print("C. _temp")
    print("D. 2nd_number")
    print()
    answer = input("Please enter your answer (a/b/c/d): ")
    #check answer

    if answer == "d":
        print("Correct! +1 point. IMPRESSIVE. That one was trickier.")
        score += 1
    else:
        print("Incorrect! Well, maybe the next one will treat you better. Though, probably not because its pretty hard.")
        print()

    print("Score = ", score, "out of 2")
    #next question
    
    #question 3
    print("+--------------------------------------------+")
    print()
    print("QUESTION 3:")
    print()
    print("What is the data type of the value 3.14 in Python?")
    print()
    print("A. int")
    print("B. float")
    print("C. str")
    print("D. double")
    print()
    answer = input("Please enter your answer (a/b/c/d): ")
    #check answer

    if answer == "b":
        print("Correct! +1 point. That one was easy though, threw you a softball.")
        score += 1
    else:
        print("Incorrect! You know I'm worried for you because that one was supposed to be easy.")
        print()
    print("Score = ", score, "out of 3")
    #next question
    
    #question 4
    print("+--------------------------------------------+")
    print()
    print("QUESTION 4:")
    print()
    print("How many times will \"Hi!\" be printed by the following loop?")
    print()
    print("for i in range(4):")
    print("    print(\"Hi!\")")
    print()
    print("A. 3")
    print("B. 4")
    print("C. 5")
    print("D. It runs forever")
    print()
    answer = input("Please enter your answer (a/b/c/d): ")
    #check answer

    if answer == "b":
        print("Correct! +1 point. Don't celebrate too soon, I've saved the best for last.")
        score += 1
    else:
        print("Incorrect! This next one will finish you.")
        print()
    print("Score = ", score, "out of 4")
    #next question
    
    #question 5
    print("+--------------------------------------------+")
    print()
    print("QUESTION 5:")
    print()
    print("What will x be equal to after this code runs?")
    print()
    print("x = 5")
    print("y = x")
    print("x = x + y")
    print("y = x - y")
    print("x = y + 3")
    print()
    print("A. 8")
    print("B. 10")
    print("C. 13")
    print("D. 15")
    print()
    answer = input("Please enter your answer (a/b/c/d): ")
    #check answer

    if answer == "a":
        print("Correct! +1 point. Whatever dude... Lucky guess.")
        score += 1
    else:
        print("Incorrect! I knew that would smoke you!")
        print()
    print("Score = ", score, "out of 5")
    
    #tally up the score and give a score dependent response

    if score == 5:
        print("Perfect score. I cannot believe this. You cheated.")
    elif score == 4:
        print("4 out of 5, pretty good. Better than I expected from you.")
    elif score == 3:
        print("3 out of 5. 60%. Do better. Hit the books.")
    elif score == 2:
        print("2 out of 5. I don't think studying can help you. Come back when your brain starts working.")
    elif score == 1:
        print("1 out of 5. One question. One. It's almost a blemish. Might as well have missed them all. What's even the point")
    else:
        print("ZERO. DESTROYED. TOTAL ANNHILIATION. I DON'T THINK THIS COMPUTER STUFF IS FOR YOU. STICK TO BANGING ROCKS TOGETHER, YOU CAVEMAN.")

    print("Farewell. Good riddance even. This was only a WARMUP. Next time, you will be HUMILIATED.")
    print("+--------------------------------------------+")