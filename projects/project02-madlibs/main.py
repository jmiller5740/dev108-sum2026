# Placeholder for Madlibs main.py file
#Jack Miller
#07/30/2026
#Dev 108

#get the users name
def get_name():
    name = input("Please tell me your name: ")
    print("Welcome ", name)
    return name
#ask the user if they want to keep playing, used in the while loop. Different questions depending on if this is the first one or not
def ask_to_play(stories):
    while True:

        if stories == 0:
            play = input("Would you like to create a story? (y/n):")
        else:
            play = input("Would you like to make another story? (y/n):")
        if play == "y":
            return True
        elif play == "n":
            return False
        else:
            print("Please try again and enter a valid input, y or n")
#choose which story to play
def choose_story():
    while True:

        choice = input("Which story? A or B? (a/b): ")
        if choice == "a":
            return "a"
        elif choice == "b":
            return "b"
        else:
             print("Please try again and enter a valid input, a or b")

#story a
def story_A(name):
    person = input("Someone you can run faster than: ")
    animal = input("An animal: ")
    weapon = input("A tool you might find in your garage: ")
    dance_move = input("A dance move: ")
    number_1 = input("A number from 3-10: ")
    number_2 = input("Another number from 1-20: ")
    verb_moving = input("A verb ending in ing: ")
    color = input("A color: ")
    print("\n-------------------------\n")
    print("results:\n")
    print(f"""Today is the day you've set aside to rob the bank. It has finally come after careful years of preparation. Since you've known them for years, you've recruited {person} for a cut to help with the job. Out front, you take some deep breaths and dawn your {animal} mask. So does {person}. Both of you step inside and approach the teller where you quickly take the lead; You draw your {weapon}, acosting the staff and customers, "Everybody get down and hit the {dance_move}". You make your way to the back, and, using your {weapon}, get the vault doors open. Alarms are blaring. Inside, there are {number_1} piles of cash atop many carts. You and {person} quickly take as much as your bags can handle, sweep the vault doors for any heros, and make for the back exit. Reaching the exit is simple, but outside there are {number_2} FBI Kia Souls. It's too late to turn back now. You and {person} bust through the doors, round the corner of the building dodging hails of gunfire, and break for the alley. {verb_moving} from alley to alley, you and {person} start shaking cops. You round the last corner and don't hear {person}. You wait for what feels like hours before accepting they may not be coming with and keep {verb_moving}. After about 30 minutes of this, you've arrived at the escape vehicle with no cops behind you. With a moment to breath, you check the spoils inside of your bag. It is then that you notice the {color} dye packs have gone off, ruining the money. {name} will be back to work on monday.""")
#story b
def story_B(name):
    country = input("A country: ")
    person = input("Someone who smells: ")
    number_1 = input("A number 3-8: ")
    hobby = input("A niche hobby that you'd keep a secret: ")
    number_2 = input("Another number, 20-50: ")
    food = input("A food with a particular smell: ")
    sun = input("Look outside and describe where the sun is in the sky: ")
    samsung = input("A product Samsung might sell that isn't a phone: ")
    
    print("\n-------------------------\n")
    print("results:\n")
    print(f""" Today is the day of your trip to {country}. The only problem is, you're late out of the door, and there is traffic due to road closures. By the time you've reached the gate, the boarding attendant tells you that the doors closed {number_1} minutes ago. You walk and walk and eventually find someone at a desk who can help you. They're able to get you onto a new flight today. Problem is, since {country} is so far away, the only route available to you now results in {number_1} layovers. Lacking an alternative, you accept the terms and wait at the next gate for your first flight. The first flight eases by. It was only {int(number_1) + 1} hours after all. But there was more flying ahead. Hours and hours go by. You've forgotten what a world outside of plane seats and airport terminals looks like. Seas of people come and go. One of the flights you spend seated next to {person}. To make time go by, you tell them all about your {hobby} hobby. Just as you've lost hope that you'd ever see ground again, the final flight ends. You must've spent {number_2} hours waiting, and even more than that in the air. You've long since figured out the hotel situation. A shuttle takes you there. As you leave the shuttle, reality sets in that there is more to life than airports and sitting down. You check in with the front desk. You suspect they smell you. You must smell like {food}. You can't remember when you even left anymore, but the sun is already {sun}. You make the final journey to your room. A divine location after all you've been through. Seated on the bed,you begin to do just a little unpacking. Upon unzipping the suitcase, a terrible fate is realized. At one of several layovers, your bag must have been mixed up, because within this one, a fairly large {samsung} is the only thing that can be found. You're too tired to care. You'll deal with it tomorrow. Zzzzzzz. 
""")
#main. welcome, initialize no. of stories variable, get name of user, loop story generation until they're finished.
def main():
    print("Welcome to My Mad libs Game")
    stories = 0
    name = get_name()
    while(ask_to_play(stories) == True):
        
        choice = choose_story()
        if choice == "a":
            story_A(name)
            
        elif choice == "b":
            story_B(name)
        stories += 1
        print(f"\nYou have created {stories} story/stories.")

    print("bye")
    




if __name__ == "__main__":
    main()