# Placeholder for project 3 character generator program
# Jack Miller
# 08/08/2026
# Project 3: Character Generator

#import random and csv for character list and rolls, time for pacing battle output
import random
import csv
import time

#constants, the top row here are index values representing their equivalent stat later
NAME, SPECIES, attack_type, flying, hp, attack, speed, dexterity, intelligence, WINS, LOSSES = range(11)

strength_mult = 0.13

#looked it up, this seems like the simplest way to do this
#define species and their attributes as a dictionary
species_data = [
    {"name": "Dragon",     "flying": True,  "attack_type": "melee", "rarity": 3},
    {"name": "Griffin",    "flying": True,  "attack_type": "melee", "rarity": 3},
    {"name": "Orc",        "flying": False, "attack_type": "melee", "rarity": 3},
    {"name": "Werewolf",   "flying": False, "attack_type": "melee", "rarity": 3},
    {"name": "Golem",      "flying": False, "attack_type": "melee", "rarity": 3},
    {"name": "Phoenix",    "flying": True,  "attack_type": "magic", "rarity": 3},
    {"name": "Minotaur",   "flying": False, "attack_type": "melee", "rarity": 3},
    {"name": "Terminator", "flying": False, "attack_type": "ranged", "rarity": 3},
    {"name": "Goblin",     "flying": False, "attack_type": "ranged", "rarity": 3},
    {"name": "Fairy",      "flying": True,  "attack_type": "magic", "rarity": 3},
    {"name": "Lich",       "flying": False, "attack_type": "magic", "rarity": 3},
    {"name": "Demon",      "flying": False, "attack_type": "magic", "rarity": 3},
    {"name": "Centaur",    "flying": False, "attack_type": "ranged", "rarity": 3},
    {"name": "F-35 Multi-role Fighter Jet", "flying": True, "attack_type": "ranged", "rarity": 1},
    {"name": "Chuck Norris", "flying": False, "attack_type": "melee", "rarity": 1},
    {"name": "Goku",       "flying": False, "attack_type": "melee",  "rarity": 1}
]

def display_character(character, piece) -> list | bool:
    """
    displays a character overview, from name to stats. returns nothing
    needs to know if this is taken from a part of a list or not
    """
    if piece:
        character = character[0]
    print("""
+-----------------------------+
 * * * * * * * * * * * * * * *
* * * Character Overview: * * *  
 * * * * * * * * * * * * * * *         
+-----------------------------+

""")
    print(f"Name: {character[0]}")
    print(f"Species: {character[1]}")
    print(f"Attack Type: {character[2]}")
    print(f"Flying: {character[3]}")
    print(f"HP: {character[4]}")
    print(f"Attack: {character[5]}")
    print(f"Speed: {character[6]}")
    print(f"Dexterity: {character[7]}")
    print(f"Intelligence: {character[8]}")
    print("\n     -------------------\n")
    print(f"Wins: {character[9]}")
    print(f"Losses: {character[10]}")
    if character[9] == 0 and character[10] != 0:
        print("Win/Loss Ratio: 0%")
    elif character[9] != 0 and character[10] == 0:
        print("Win/Loss Ratio: 100%")
    elif character[9] == 0 and character[10] == 0:
        print("Win/Loss Ratio: 0/0")
    else:
        print(f"Win/Loss Ratio: {float(character[9])/float(character[10])}")
    print("\n+-----------------------------+\n")
def search_name(char_list) -> list:
    """"
    searches through the character list by name
    """
    
    while True:
        search_term = input("Enter a name to search for (or press Enter to return): ")

        if search_term == "":
            return None

        exact_matches = []
        partial_matches = []

        for position, character in enumerate(char_list):
            name = character[NAME]
            if name.lower() == search_term.lower():
                exact_matches.append([character, position])
            elif search_term.lower() in name.lower():
                partial_matches.append([character, position])

        results = exact_matches + partial_matches

        if results:
            
            for index, result in enumerate(results, start=1):
                character = result[0]
                #print(f"{index}. {character[NAME]} ({character[SPECIES]})")
            
            return results
        else:
            print(f"No characters found matching '{search_term}'.\n")
def search_species(char_list) -> list:
    """"
    searches through the character list by species
    """
    while True:
        search_term = input("Enter a species to search for (or press Enter to return): ")

        if search_term == "":
            return None

        matches = []
        for position, character in enumerate(char_list):
            species = character[SPECIES]
            if species.lower() == search_term.lower():
                matches.append([character, position])

        if matches:
            print()
            for index, result in enumerate(matches, start=1):
                character = result[0]
                print(f"{index}. {character[NAME]} ({character[SPECIES]})")
            print()
            return matches
        else:
            print(f"No characters found with species '{search_term}'.\n")

def pick_random_character(char_list, exclude=None):
    """
    Randomly selects an existing saved character instead of loading or rolling one.
    'exclude' can be passed a character already chosen (e.g. the player) so the
    same character can't accidentally be picked to fight itself.
    Returns None if there's no eligible character to pick from.
    """
    pool = [character for character in char_list if character is not exclude]
    if not pool:
        print("\nNo saved characters available to pick from.\n")
        return None
    chosen = random.choice(pool)
    print(f"\nRandomly selected: {chosen[NAME]} ({chosen[SPECIES]})\n")
    return chosen

def roll_dice(character_num) -> int:
    """
    Generates rolls for named character.
    Needs int, if 1st, its the player, if 2nd its the opponent. Returns complete character as list,
    including attack type, species, and flight

    """
    new_character = []
    rarity_scores = []
    for character in species_data:
        rarity_scores.append(character["rarity"])
    species = random.choices(species_data, weights=rarity_scores, k=1)[0]
    shiny = random.randint(1,100)
    if shiny == 1:
        species["name"] = "Shiny " + species["name"]
        print("\nYou rolled a shiny!\n")
    if species["flying"] == True:
        flight = "flying"
    else:
        flight = "non-flying"
    att_type = species["attack_type"]

    print("\nThis character will be a:", flight, att_type, species["name"],"\n")
    roll = random.randint(1, 20)
    hp = roll
    hp_2 = random.randint(1,20)
    print("The HP roll is a:", roll, "\n")
    if species["rarity"] == 1:
        if hp_2 > hp:
            hp = hp_2
            print("The special character rerolled an improved stat:", hp, "\n")
    if species["name"] == "Dragon" or species["name"] == "Orc" or species["name"] == "Golem" or species["name"] == "Demon" or species["name"] == "Goku":
        hp *= 2.2
        if species["name"] == "Golem":
            hp += 61
        elif species["name"] == "Goku":
            hp += 40
        elif species["name"] == "Dragon" or species["name"] == "Orc":
            hp += 31
        else:
            hp += 25 
    elif species["name"] == "Griffin" or species["name"] == "F-35 Multi-role Fighter Jet" or species["name"] == "Minotaur" or species["name"] == "Werewolf" or species["name"] == "Terminator": 
        hp *= 1.8
        if species["name"] == "F-35 Multi-role Fighter Jet":
            hp += 34
        elif species["name"] == "minotaur" :
            hp += 31
        else:
            hp += 24
    else:
        hp *= 1.5
        hp += 18
    hp = int(hp)
    print("Making an HP of: ", hp)
    input("\n\nPress Enter to continue\n")
    roll = random.randint(1, 20)
    strength = roll
    strength_2 = random.randint(1,20)
    print("The Strength roll is a:", roll, "\n")
    if species["rarity"] == 1:
            if strength_2 > strength:
                strength = strength_2
                print("The special character rerolled an improved stat:", strength, "\n")
    if species["name"] == "Goblin" or species["name"] == "F-35 Multi-role Fighter Jet" or species["name"] == "Goku" or species["name"] == "Chuck Norris":
        strength *= 2.2
        if species["name"] == "Goblin":
            strength += 45
        elif species["name"] == "F-35 Multi-role Fighter Jet":
            strength += 55
        elif species["name"] == "Chuck Norris" or species["name"] == "Goku":
            strength += 37
    elif species["name"] == "Werewolf" or  species["name"] == "Terminator" or  species["name"] == "Lich" or species["name"] == "Centaur" or species["name"] == "Griffin"  or species["name"] == "Demon" or species["name"] == "Dragon":
        strength *= 1.8
        strength += 28
    else:
        strength *= 1.4
        strength += 18
        if species["name"] == "Golem":
            strength *= 0.5
    if species["attack_type"] == "magic":
        strength *= 1.25
    strength = int(strength)
    print("Making a Strength of: ", strength)
    input("\n\nPress Enter to continue\n")
    roll = random.randint(1, 20)
    speed = roll
    speed_2 = random.randint(1,20)
    print("The Speed roll is a:", roll, "\n")
    if species["rarity"] == 1:
            if speed_2 > speed:
                speed = speed_2
                print("The special character rerolled an improved stat:", speed, "\n")
    if species["name"] == "Dragon" or species["name"] == "Golem" or species["name"] == "Orc":
        speed = int(speed * 0.6)
        if species["name"] == "Golem":
            speed += 16
        else:
            speed += 24
    
    elif species["name"] == "Werewolf" or  species["name"] == "Terminator" or  species["name"] == "Lich" or species["name"] == "Griffin"  or species["name"] == "Demon"  or species["name"] == "Phoenix"  or species["name"] == "Fairy"  or species["name"] == "Minotaur":
        speed = int(speed * 0.8)
        speed += 32
    else:
        if species["name"] == "Goku" or species["name"] == "F-35 Multi-role Fighter Jet":
            speed += 50
        else:
            speed += 40
    if species["attack_type"] == "ranged":
        speed *= 1.5
    speed = int(speed)
    print("Making a Speed of: ", speed)
    input("\n\nPress Enter to continue\n")

    roll = random.randint(1, 20)
    dexterity = roll
    dexterity_2 = random.randint(1,20)
    print("The Dexterity roll is a:", roll, "\n")
    if species["rarity"] == 1:
            if dexterity_2 > dexterity:
                dexterity = dexterity_2
                print("The special character rerolled an improved stat:", dexterity, "\n")
    if species["name"] == "Minotaur" or species["name"] == "Goblin" or species["name"] == "F-35 Multi-role Fighter Jet" or species["name"] == "Goku" or species["name"] == "Chuck Norris":
        dexterity *= 2
    dexterity = int(dexterity)
    print("Making a Dexterity of: ", dexterity)
    input("\n\nPress Enter to continue\n")
    

    
    roll = random.randint(1, 20)
    intelligence = roll
    intelligence_2 = random.randint(1,20)
    intelligence = int(intelligence)
    print("The Intelligence roll is a:", roll, "\n")
    if species["rarity"] == 1:
            if intelligence_2 > intelligence:
                intelligence = intelligence_2
                print("The special character rerolled an improved stat:", intelligence, "\n")
    if species["name"] == "Terminator":
        intelligence *= 2
    
    print("Making an Intelligence of: ", intelligence)
    input("\n\nPress Enter to continue\n")

    if character_num == 1:
        name = input("Give your Character a name: ")
    else:
        name = input("Give your Opponent a name: ")

    new_character.append(species["name"])
    new_character.append(att_type)
    new_character.append(flight)
    new_character.append(hp)
    new_character.append(strength)
    new_character.append(speed)
    new_character.append(dexterity)
    new_character.append(intelligence)
    new_character.insert(0, NAME)
    new_character.append(0)
    new_character.append(0)


    return new_character


def get_saved_chars():
    """"
    loads and returns a list of all saved characters. returns a 2d list of characters
    """
    loaded_list = []
    try:
        with open("character_list.csv", "r", newline="") as csv_file:
            reader = csv.reader(csv_file)
            #skips header
            next(reader) 
            #traverses csv and makes 2d list of characters
            for char in reader:
                name = char[0]
                species = char[1]
                attack_type = char[2]
                ###converts the text saved to the character describing flying or non-flying to a boolean true/false
                flying = char[3]
                #convert all these to int
                hp = int(char[4])
                attack = int(char[5])
                speed = int(char[6])
                dexterity = int(char[7])
                intelligence = int(char[8])
                wins = int(char[9])
                losses = int(char[10])
                

                loaded_list.append([name, species, attack_type, flying, hp, attack, speed, dexterity, intelligence, wins, losses])
            print(f"Successfully loaded {len(loaded_list)} characters.")
    #no character list
    except FileNotFoundError:
        print("No Characters Found.")
        pass   

    return loaded_list

def save_character_file(character_list):
    with open("character_list.csv", "w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Name", "Species", "Attack Type", "Flying", "HP", "Attack", "Speed", "Dexterity", "Intelligence", "Wins", "Losses"])
        writer.writerows(character_list)
def char_list_editor(char_list, read) -> list | bool:
    """
    displays a list of characters, needs character list and bool for read only mode
    In delete mode, will return a list. List contains the same characters minus the deleted ones
    if no characters are deleted, returns the same list
    """
    
    while True:
        print(f"""
    
    1. List all characters
    
    2. Search by Name
    
    3. Search by Species

    """)
        while True:
            if read:
                menu_option = input("Please enter 1, 2 or 3: ").strip()
                if menu_option in ["1", "2", "3"]:
                    menu_option = int(menu_option)
                    break
            else:
                menu_option = input("Please enter 1, 2 or 3. Or enter to return:\n").strip()
                if menu_option in ["1", "2", "3", ""]:
                    if menu_option != "":
                        menu_option = int(menu_option)
                    break

        working_list = char_list
        mod = False
        if menu_option == 2:

            working_list = search_name(char_list)
            menu_option = 1
            mod = True
    
        elif menu_option == 3:
            working_list = search_species(char_list)
            menu_option = 1
            mod = True
        else:
            pass
    
        if menu_option == 1:
    
            if len(char_list) >= 1:
                print("""
    +-----------------------------+
     * * * * * * * * * * * * * * *
    * * * * CHARACTER LIST: * * * *
     * * * * * * * * * * * * * * *         
    +-----------------------------+
    \n
    """)
                
        
                while True:
                
                
                    if read == True:
    
                        while True:
                            i = 0
                            
                            if mod == True:
                                print("Found these:")
                            for character in working_list:
                                i += 1
                                if mod:
                                    print(f"# {i}. {character[0][0]} ({character[0][1]})\n")
                                else:
                                    print(f"# {i}. {character[0]} ({character[1]})\n")
    
                            try:         
                               # if choice == "":
                                #    working_list = char_list
                                 #   mod = False
                                  #  break
                                choice = int(input("Enter a number to view a character's stats and select them. Press Enter to go back: "))
                                if 1 <= choice <= len(working_list):
                                    break
    
                                else:
                                    print("\nPlease enter a valid number or hit enter.")
                            except ValueError:
                                print("\nPlease enter a valid character.\n")
                        
                    else:
                        while True:
                            choice = ""
                            i = 0
                            for character in working_list:
                                i += 1
                                if mod:
                                    print(f"# {i}. {character[0][0]} ({character[0][1]})\n")
                                else:
                                    print(f"# {i}. {character[0]} ({character[1]})\n")
                            try:         
                                choice = input("Enter a number to view a character's stats or delete them, or return to menu by pressing enter: ")
                                if choice == "":
                                    working_list = char_list
                                    mod = True
                                    break
                                elif 1 <= (int(choice)) <= len(working_list):
                                    break
                                else:
                                    print("\nNumber is out of range. Try again.")
                            except ValueError:
                                print("\nPlease enter a valid number, or hit enter to return to the main menu.\n")
                    
                    if choice == "" and read == False:
                        if mod == True:
                            mod = False
                            break
                        
                        else:
                            
                            return working_list
                    
    
      
                    choice = int(choice)
                    if 1 <= choice <= len(working_list):
                
                        selection = working_list[choice - 1]
                        
                        display_character(selection, mod)
                        if read == True:
                            while True:
                                try:
                                    char_options = int(input("""
    +-----------+                
       OPTIONS
                    
    1. Return to Character List.
    
    2. Select Character.
             
    +-----------+ 
                    """)
                    )
                                    if char_options == 1:
                                        working_list = char_list
                                        break
                                    elif char_options == 2:
                                        if mod:
                                            return selection[0], selection[1]
                                        else:
                                            return selection, choice
                                    else:
                                        print("Please enter a valid option: (1 or 2)\n")
                                except ValueError:
                                    print("\nPlease enter a valid number: (1 or 2)")
                    
                    
                        else:
                            char_options = 0
                            while char_options != 1:
                                char_options = int(input("""
    +-----------+                
       OPTIONS
    
    1. Return to Character List.
    2. Delete Character.
    3. Return to menu.
    
    +-----------+ 
    """))
                                if char_options == 1:
                                    
                                    break
                                elif char_options == 2:
                                    while True:
    
                                        confirm = input("Are you sure? (y/n): ")
                                        if confirm == "y":
                                            if mod:
                                                char_list.pop(selection[1]) 
                                                print(f"{selection[0][0]} has been deleted.\n")   
                                            else:
                                                char_list.pop(choice - 1)
                                                print(f"{selection[0]} has been deleted.\n")
                                            char_options = 1
                                            menu_option = 1
                                            working_list = char_list
                                            mod = False
                                            break
                                            
                                        elif confirm == "n":
                                            break
                                        else:
                                            print("Please enter a valid input: (y or n)")
                                elif char_options == 3:
                                    return char_list
                                else:
                                    print("Please enter a valid option: (1/2/3)\n")
                    else:
                        print("That's not a valid input. Please enter a character slot or hit enter. \n")
    
            else:
                print("\nNo characters in list\n")
                return False
        elif menu_option == "" and read == False:
            return char_list
            
        else:
            print("Please enter a valid input!")
            
#tons of functions to handle battle logic. Absolute mess. Horrible work. Too many if/elif/else statements already and it gets worse
#I should have done this differently but I'm much too deep now and I want to be done

#create a ton of states based on character stats and unique passives
#inquired to ai for the idea to make states to handle the battle logic
def make_state(character):
    
    cur_character = {
        "name": character[NAME],
        "species": character[SPECIES],
        "attack_type": character[attack_type],
        "flying": character[flying],
        "max_hp": character[hp],
        "hp": character[hp],
        "attack": character[attack],
        "speed": character[speed],
        "dexterity": character[dexterity],
        "intelligence": character[intelligence],
        "wins": character[WINS],
        "losses": character[LOSSES],
        "potion_used": False,
        "revived": False,
        "ultra_instinct": False,
        "summons": 0,
        "possession_active": False,
    }

    return cur_character

#monstrosity. I know there are better ways of doing this but i need to finish this
#many if statements declaring abilities at the start of the game
def announce_passives(state):
    species = state["species"]

    if state["attack_type"] == "melee":
        print(f"{state['name']} is Melee: Ready to brawl, reduced damage.")
    if species == "Golem":
        print(f"The {state['name']}'s  stone body provides increased damage reduction.")
    print(state["flying"])
    if state["flying"] == "flying":
        print(f"{state['name']} flies, gaining a chance to dodge attacks.")
    if species == "Fairy":
        print(f"{state['name']}'s hallowed abilities provide an increased chance to dodge.")
    if species == "Phoenix":
        print(f"{state['name']} rises from its ashes.")
    if species == "Lich":
        print(f"{state['name']} may summon skeleton mages to aid in battle.")
    if species == "Werewolf":
        print(f"{state['name']}'s primal hunger grants lifesteal on attacks.")
    if species in ("Terminator", "Centaur"):
        print(f"{state['name']}'s attacks are precise and cannot be dodged.")
    if species == "Demon":
        print(f"{state['name']} may possess its opponent, weakening their attacks.")
    if species == "Chuck Norris":
        print(f"{state['name']} may leverage the fist under his beard to attack twice.")
    if state["intelligence"] > 15:
        print(f"{state['name']} is smart enough to prepare a health potion for emergencies.")

#checks if the character has enough intelligence to wield a potion
def check_potion(state):
    if state["intelligence"] > 15 and not state["potion_used"] and state["hp"] > 0:
        if state["hp"] <= state["max_hp"] * 0.30:
            heal = round(state["max_hp"] * 0.25)
            state["hp"] = min(state["hp"] + heal, state["max_hp"])
            state["potion_used"] = True
            print(f"{state['name']} drank a health potion and healed {heal} hp.")

#awesome goku ultra instinct mode below 20% hp
def check_goku(state):
    
    if state["species"] == "Goku" and not state["ultra_instinct"] and state["hp"] > 0:
        if state["hp"] <= state["max_hp"] * 0.20:
            state["ultra_instinct"] = True
            print(f"{state['name']} Goku awakens his divine ultra instinct, dodging purely on instinct. Queue the music!")
                #https://www.youtube.com/watch?v=Upsm3E2NUI8

#key attack damage function
def calculate_damage(attacker):
    damage = attacker["attack"] * strength_mult
    if random.randint(1, 100) <= attacker["dexterity"]:
        bonus = damage * 0.5
        damage *= 1.5
        print(f"{attacker['name']} crit for an extra {bonus} damage.")
    return damage

#huge mistake. Really awful to incorporate this mechanic. Needed help on this
def determine_demon_possession(player_state, enemy_state):
    for demon, opponent in [(player_state, enemy_state), (enemy_state, player_state)]:
        if demon["species"] == "Demon":
            if random.randint(1, 100) <= 25:
                #fairy counter
                if opponent["species"] == "Fairy":
                    print(f"{opponent['name']}'s fairy magic counters {demon['name']}'s possession attempt!")
                else:
                    demon["possession_active"] = True
                    print(f"{demon['name']} possesses {opponent['name']}, their attacks wane in sheer terror.")

#bulk of attacking logic. Also a bit ugly.
def perform_attack(attacker, defender):
    #if they're dead, don't attack
    if defender["hp"] <= 0:
        return

    can_be_dodged = attacker["species"] not in ("Terminator", "Centaur")
    #can't dodge these two
    dodged = False

    if can_be_dodged:
        if defender["species"] == "Goku" and defender["ultra_instinct"]:
            roll = random.randint(1, 100)
            print("roll")
            if roll <= 85:
                print(f"{defender['name']} Effortlessly dodges the attack with his Ultra Instinct.")
                dodged = True
        elif defender["flying"] == "flying":
            #fairy rolls to dodge twice
            if defender["species"] == "Fairy" :
                checks = 2
            else:
                checks = 1
            for i in range(checks):
                roll = random.randint(1, 100)
                
                if roll <= 15:
                    dodged = True
                    break
    if dodged:
        print(f"{defender['name']} dodged the attack successfully.")
        time.sleep(1)
        return

#handle damage numbers using the calculate damage function

    damage = calculate_damage(attacker)
   #melee take less damage, golem even less
    if defender["attack_type"] == "melee":
        damage *= 0.85
        if defender["species"] == "Golem":
            damage *= 0.825
    #possession. Happens despite move order, which made this part much more tedious. Basically a defensive effect in practicality
    if defender["possession_active"]:
        damage *= 0.65

    

    defender["hp"] -= damage
    defender["hp"] = round(defender["hp"])
    damage = round(damage)
    print(f"{attacker['name']} attacks {defender['name']} for {damage} damage ")
    print(f"({defender['name']} HP: {defender['hp']}/{defender['max_hp']})")
    time.sleep(1)

    #werewolf lifesteal, no move priority
    if attacker["species"] == "Werewolf":
        heal = (damage * 0.15)

        attacker["hp"] = min(attacker["hp"] + heal, attacker["max_hp"])
        attacker["hp"] = round(attacker["hp"])
        print(f"{attacker['name']} heals {heal} HP from lifesteal.")

    #see if goku is low enough to go ultra instinct
    
    check_goku(defender)

    #see if characters have a potion and can use it
    check_potion(defender)

    #phoenix revive logic
    
    #if its below lethal threshold, is a phoenix, and hasn't revived already, revive. up the stats and heal
    if defender["hp"] <= 0 and defender["species"] == "Phoenix" and not defender["revived"]:
        defender["revived"] = True
        defender["hp"] = round(defender["max_hp"] * 0.60)
        defender["speed"] = round(defender["speed"] * 1.20)
        defender["attack"] = round(defender["attack"] * 1.20)
        print(f"{defender['name']} Rises from an inferno of ash, reborn."
              f"Phoenix revives with {defender['hp']} HP, gaining increased speed and attack!")

    #can't take turn if dead
def take_turn(attacker, defender):
    if defender["hp"] <= 0:
        return

#chuck norris double attack
    attacks_this_turn = 1
    if attacker["species"] == "Chuck Norris":
        if random.randint(1, 100) <= 40:
            attacks_this_turn = 2
            print(f"{attacker['name']} unleashes a hidden fist striking twice!")

    #attack several times
    for i in range(attacks_this_turn):
        if defender["hp"] <= 0:
            break
        perform_attack(attacker, defender)

    #lich summon roll
    if attacker["species"] == "Lich":
        if random.randint(1, 100) <= 30:
            attacker["summons"] += 1
            print(f"{attacker['name']} summons a skeleton mage. Total summons: {attacker['summons']}")

    if attacker["species"] == "Lich" and attacker["summons"] > 0 and defender["hp"] > 0:
        bonus_damage_total = 0
        for _ in range(attacker["summons"]):
            bonus_damage_total += (round(attacker["attack"] * 0.25) * strength_mult)
        defender["hp"] -= bonus_damage_total
        print(f"{attacker['summons']} skeleton mage(s) attack alongside {attacker['name']}, "
              f"dealing {bonus_damage_total} bonus damage.")
        #check if a potion can be used
        check_potion(defender)
    
#leveling system: winner gets a small permanent stat bump, applied directly to
#their raw character list (not the temporary battle "state" dict), so it's what
#actually gets written to the CSV afterward
def level_up(character):
    """
    Bumps a winning character's core stats up a little to simulate gaining
    experience from the fight. Modifies the character's list in place.
    """
    hp_gain = random.randint(2, 5)
    attack_gain = random.randint(1, 3)
    speed_gain = random.randint(0, 2)
    dex_gain = random.randint(0, 1)

    character[hp] += hp_gain
    character[attack] += attack_gain
    character[speed] += speed_gain
    character[dexterity] += dex_gain

    print(f"\n{character[NAME]} gained experience from the battle and leveled up!")
    print(f"HP +{hp_gain}, Attack +{attack_gain}, Speed +{speed_gain}, Dexterity +{dex_gain}")
    time.sleep(1.5)

def play_game(player_char, player_from_save, enemy_char, enemy_from_save, character_list, spot) -> list | bool | list | bool| list | int:
    """
    play game with both characters, needs two characters, and list of characters for editting
    also passes through booleans to know if both the player and the enemy character are from saves
    finally, passes the index for the list the saved character comes from, so it can increment wins on that character
    """
    player_state = make_state(player_char)
    enemy_state = make_state(enemy_char)

    print("\nBEGIN!\n")
    announce_passives(player_state)
    announce_passives(enemy_state)

    round_number = 1
    while player_state["hp"] > 0 and enemy_state["hp"] > 0:
        print(f"\n--- Round {round_number} ---")
        time.sleep(1)
        #reset possession
        player_state["possession_active"] = False
        enemy_state["possession_active"] = False
        determine_demon_possession(player_state, enemy_state)

        if player_state["speed"] >= enemy_state["speed"]:
            first, second = player_state, enemy_state
        else:
            first, second = enemy_state, player_state

        take_turn(first, second)
        if second["hp"] > 0:
            take_turn(second, first)
        input("\nPress Enter to continue: ")
        round_number += 1

    if player_state["hp"] <= 0:
        
        winner(player_state["hp"], enemy_state["hp"],player_state["name"], enemy_state["name"], False)
        losses = player_state["losses"] + 1
        wins = player_state["wins"]
        enemy_wins = enemy_state["wins"] + 1
        enemy_losses = enemy_state["losses"]
        #enemy won this one, so the enemy is the one who levels up
        level_up(enemy_char)
    else:
        winner(player_state["hp"], enemy_state["hp"], player_state["name"], enemy_state["name"], True )
        wins = player_state["wins"] + 1
        losses = player_state["losses"]
        enemy_wins = enemy_state["wins"]
        enemy_losses = enemy_state["losses"] + 1
        #player won this one, so the player is the one who levels up
        level_up(player_char)

    #record the enemy's updated wins/losses directly on their list entry. This works
    #whether the enemy came from a save (same list object already living in
    #character_list) or was freshly rolled (gets appended with these values below)
    enemy_char[WINS] = enemy_wins
    enemy_char[LOSSES] = enemy_losses

    if wins == 0 and losses != 0:
        win_rate = "0%"
    elif wins != 0 and losses == 0:
        win_rate = "100%"
    elif wins == 0 and losses == 0:
        win_rate = "0/0"
    else:
        win_rate = float(wins)/float(losses)
    if player_from_save == True:
        character_list[spot][WINS] = wins
        character_list[spot][LOSSES] = losses
        
    print("+1 Win")
    print(f"""

{player_state["name"]} Wins: {wins}

{player_state["name"]} Losses: {losses}

{player_state["name"]} Win Rate: {win_rate}

""")
    input("Hit enter to continue: ")
    while player_from_save == False:
        save = input("\nWould you like to Save your character? (y/n): ")
        if save == "y":
            player_char[9] = wins
            player_char[10] = losses
            
            character_list.append(player_char)
            print("\n Character Saved.\n")
            break
        elif save == "n":
            break
        else:
            print("\nPlease enter a valid input: (y or n)\n")
    while enemy_from_save == False:
            save = input("\nWould you like to Save your enemy character? (y/n): ")
            if save == "y":
                character_list.append(enemy_char)
                print("\n Character Saved.\n")
                break
            elif save == "n":
                break
            else:
                print("\nPlease enter a valid input: (y or n)\n")
    return character_list
                

            
            
def winner(hp_1, hp_2, name_1, name_2, plyr_win) -> int | int | str | str | bool:
    """
    determine winner, prints winner and final hps. needs both hps, both names, player win/loss

    """
    if plyr_win == True:
        print(f"""Player Wins! :

{name_1} : {hp_1} HP
        
{name_2} : 0 HP
        
""")
    else:
        print(f"""Enemy Wins! :

{name_2} : {hp_2} HP
                
{name_1} : 0 HP
                
""")
    print("Good Game\n")

def main():
    print("loading saved characters...")
    character_list = get_saved_chars()
    save_character_file(character_list)
    print("""
+--------------------------------------------------------------------------------------+
****************************************************************************************
+--------------------------------------------------------------------------------------+
                                                              _
                                                             | |         _
               /---------------------------------------------| |_______ | |
              <===========================================[]=|_______(-:|
               \\---------------------------------------------| |        |_|
                                                             |_|
     ⠀⠀⢱⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀                                                  ⠀⠀⠀⢱⣆⠀⠀⠀⠀⠀⠀
     ⠀⠀⠈⣿⣷⡀⠀⠀⠀                                                          ⠈⣿⣷⡀⠀⠀⠀⠀
     ⠀⠀⢸⣿⣿⣷⣧⠀⠀⠀⠀⠀⠀⠀⠀                                                 ⠀⢸⣿⣿⣷⣧⠀⠀⠀
   ⠀⠀⡀⢠⣿⡟⣿⣿⣿⡇⠀      °º¤ø,¸¸,ø¤º°`°º¤ø,¸,ø¤°º¤ø,¸¸,ø¤º°`°º¤ø,¸       ⡀⢠⣿⡟⣿⣿⣿⡇⠀⠀
    ⠀⣳⣼⣿⡏⢸⣿⣿⣿⢀⠀                                                  ⠀⠀⣳⣼⣿⡏⢸⣿⣿⣿⢀⠀
  ⠀⠀⣰⣿⣿⡿⠁⢸⣿⣿⡟⣼⡆                THE RPG BATTLE SIM                ⣰⣿⣿⡿⠁⢸⣿⣿⡟⣼⡆
⢰⢀⣾⣿⣿⠟⡀⠀⣾⢿⣿⣿⣿⣿                                               ⢰⢀⣾⣿⣿⠟⡀⠀⣾⢿⣿⣿⣿⣿
⢸⣿⣿⣿⡏⠀⠀⠀⠃⠸⣿⣿⣿⡿     °º¤ø,¸¸,ø¤º°`°º¤ø,¸,ø¤°º¤ø,¸¸,ø¤º°`°º¤ø,¸  ⢸⣿⣿⣿⡏⠀⠀⠀⠃⠸⣿⣿⣿⡿
⢳⣿⣿⣿⠀⠀⠀⠀⠀ ⠀⢹⣿⡿⡁                                                ⢳⣿⣿⣿⠀⠀⠀⠀⠀⠀⢹⣿⡿⡁
⠀⠹⣿⣿⡄⠀⠀⠀⠀⠀⢠⣿⡞⠁                                                  ⠹⣿⣿⡄⠀⠀⠀⠀⠀⢠⣿⡞⠁
⠀⠀⠈⠛⢿⣄⠀⠀⠀⣠⠞⠋                                                    ⠀⠀⠈⠛⢿⣄⠀⠀⠀⣠⠞⠋⠀⠀
⠀⠀⠀⠀⠀⠀⠉⠀⠀⠀⠀⠀⠀⠀⠀                                                      ⠀⠀⠉⠀⠀⠀⠀⠀⠀
               _         | |
              | | _______| |---------------------------------------------\\
              |:-)_______|==[]============================================>
              |_|        | |---------------------------------------------/
                         |_|

+--------------------------------------------------------------------------------------+
****************************************************************************************
+--------------------------------------------------------------------------------------+

""")

    while True:
        while True:
            menu_option = input("""
+------------------------------------+                
              
             ************
             *** MENU ***
             ************

1. Generate Character / Enter Battle

2. View / Edit Character List 

3. Exit

+------------------------------------+ 

Selection: (1/2/3) """)
            if menu_option in ["1", "2", "3"]:
                menu_option = int(menu_option)
                break
            else:
                print("\nPlease enter a valid input\n")
        if menu_option == 1:
            while True:
                while True:

                    gen_char = input("""\n\nWould you like to:

1. Load your character from a save?

2. Generate a character from scratch?

3. Pick a random saved character?

Please enter 1, 2 or 3:

""").strip()

                    if gen_char in ["1", "2", "3"]:
                        gen_char = int(gen_char)
                        break
    
                    
                    print("\nInvalid choice. Please enter 1, 2 or 3.")

                if gen_char == 1:
                    plyr_char, spot = char_list_editor(character_list, True)
                    player_from_save = True
                    spot = spot - 1
                    if plyr_char == False:
                        print("No characters found. Starting character generation process.")
                        plyr_char = roll_dice(1)
                        player_from_save = False
                        spot = len(character_list)-1
                        break
                    else:
                        break
                elif gen_char == 2:
                    plyr_char = roll_dice(1)
                    player_from_save = False
                    spot = len(character_list)-1
                    
                    break
                elif gen_char == 3:
                    #randomly grab an existing saved character instead of picking one manually
                    plyr_char = pick_random_character(character_list)
                    if plyr_char is None:
                        print("No characters found. Starting character generation process.")
                        plyr_char = roll_dice(1)
                        player_from_save = False
                        spot = len(character_list)-1
                    else:
                        player_from_save = True
                        spot = character_list.index(plyr_char)
                    break
                else: 
                    print("Please enter a valid input: (1, 2 or 3)\n")

            while True:
                #just generate 1 or full battle
                battle = input("\nWould you like to battle? (y or n:) ")
                if battle == "y":
                    break
                elif battle == "n":
                    while player_from_save == False:
                        do_save = input("Would you like to save your character? (y or n): ")
                        if do_save == "y":
                            character_list.append(plyr_char)
                            save_character_file(character_list)
                            break
                        elif do_save == "n":
                            break
                        else:
                            print("\nPlease enter a valid input: (y or n)")
                    break
                else:
                    print("\nPlease enter a valid input: (y or n)")




            if battle == "y":
                while True:
                    gen_char = input("""\n\nNow for your enemy:
Would you like to:

1. Load the enemy character from a save?

2. Generate a character from scratch?

3. Pick a random saved character?

Please enter 1, 2 or 3:

""").strip()
                    if gen_char in ["1", "2", "3"]:
                        gen_char = int(gen_char)
                        break
                    print("\nInvalid choice. Please enter 1, 2 or 3.")

                #generate enemy and start battle
                if gen_char == 1:
                    enemy_char, spot_2 = char_list_editor(character_list, True)
                    enemy_from_save = True
                    
                    if enemy_char == False:
                        print("No characters found. Starting character generation process.")
                        enemy_char = roll_dice(2)
                        enemy_from_save = False
                        
                    #do battle, get back updated character list of characters saved from match
                    character_list = play_game(plyr_char, player_from_save, enemy_char, enemy_from_save, character_list, spot)
                    save_character_file(character_list )

                elif gen_char == 2:
                    enemy_char = roll_dice(2)
                    enemy_from_save = False
                    spot = len(character_list)-1
                    
                    #do battle, get back updated character list of characters saved from match
                    character_list = play_game(plyr_char, player_from_save, enemy_char, enemy_from_save, character_list, spot)
                    save_character_file(character_list)
                elif gen_char == 3:
                    #randomly grab an existing saved character, excluding whichever one the player is using
                    enemy_char = pick_random_character(character_list, exclude=plyr_char)
                    if enemy_char is None:
                        print("No characters found. Starting character generation process.")
                        enemy_char = roll_dice(2)
                        enemy_from_save = False
                    else:
                        enemy_from_save = True

                    #do battle, get back updated character list of characters saved from match
                    character_list = play_game(plyr_char, player_from_save, enemy_char, enemy_from_save, character_list, spot)
                    save_character_file(character_list)
                else: 
                    print("Please enter a valid input: (1, 2 or 3)\n")
            
                
        elif menu_option == 2:
            list = char_list_editor(character_list, False)
            if list == False:
                print("No saved characters found, returning to menu.")
            else:
                character_list = list
                save_character_file(character_list)      
        elif menu_option == 3:
            print("\nThanks for playing. Bye!")
            exit()
        else:
            print("\nPlease enter a valid input: (1/2/3) \n")


main()