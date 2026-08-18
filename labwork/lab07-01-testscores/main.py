# Starting file for Exercise 6.1 in our textbook

def display_welcome():
    print("The Test Scores program")
    print("Enter 'x' to exit")
    print("")

def get_scores():
    all_scores = []
    
    while True:
        score = input("Enter test score: ")
        if score == "x":
            break
        else:
            score = int(score)
            if score >= 0 and score <= 100:
                all_scores.append(score)
                
            else:
                print("Test score must be from 0 through 100. " +
                      "Score discarded. Try again.")
    return(all_scores)

def process_scores(score_list):
    #number of scores
    count = len(score_list)
    # calculate average score, get score total, find low, high, median
    score_total = 0
    if count % 2 == 0:
        middle = int(count/2)
        
    else:
        middle = int(count // 2 + 1)
        
    low = 100
    high = 0
    i = 1
    
    for score in score_list:
        
        score_total += score
        #if score is lower than the current lowest, make new lowest
        
        if score < low:
            low = score
        #if score is higher than the highest, make new highest
        elif score > high:
            high = score
        #if this number is the median, what is it
        if middle == i:
            
        #if two numbers are the median, find the average between them
            if count % 2 == 0:
                median = (score_list[i] + score_list[i+1])/2
        #if its one just do the one
            else:
                median = score_list[i]
        i += 1
    average = score_total / count
    
                
    # format and display the result
    print()
    print("Score total:       ", score_total)
    print("Number of Scores:  ", count)
    print("Average Score:     ", average)
    print("Highest score:     ", high)
    print("Lowest score:      ", low)
    print("Median score:      ", median)

def main():
    display_welcome()
    score_list = get_scores()
    process_scores(score_list)
    print("")
    print("Bye!")

# if started as the main module, call the main function
if __name__ == "__main__":
    main()
