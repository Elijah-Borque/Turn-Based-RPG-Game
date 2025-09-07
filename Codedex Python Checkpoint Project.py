import random

print("Welcome to [insert title here], a short RPG game!")
print("Select an option:")
menu_answer = int(input("1) Start Game          2) Exit\n"))
if menu_answer == 2:
    exit
else:
    player_hp = 10
    player_hp_max = 10
    player_xp = 0
    player_xp_goal = 0
    player_lvl = 1
    player_dice = 0
    player_defend = False
    healing_flask_charge = 1
    healing_flask_charge_max = 1
    player_turn = False

    print("The game is now beginning...\n")
    player_name = input("Please enter a name for your character: ")
    print("")
    print("Welcome", player_name, "to the world of [insert title here]. A beautiful place: lush green of the plains and trees, peaceful chirping of the doves, joyful smiles and laughter all around town.")
    print("You are a well renowned blacksmith: most famous for procuring the finest of magically imbued weapons.")
    print("Most sought for are the Hell-Riser twin dagger blades imbued with the flames of a slain beast dragon, found only deep within the volcano in the lava stricken region.")
    print("But not many know of your true identity: A once legendary guildsman who would take on the most dangerous of quests to protect the peace and prosperity of [insert title here]")
    print("Of course, that is how you were able to craft the Hell-Riser blades. The dragon was set to lay waste to your world by causing the volcano to erupt a spew lava all over not just your town, the entire region.")
    print("But of course, you took up your arms, your bravery, your courage, and slayed the dragon before havoc was wreaked.\n")

    print("Much time has passed since then, and there has been peace and calm.")
    print("You took passion into your craft, and over time you became not known because of your bravery, but because of your kindness and selflessness all over town.")
    print("Unfortunately, that time has come to an abrupt end...\n")

    print("Now, enter the Skeleton Lord!")
    print("Spontaneously, the Skeleton Lord arose through a portal from the Underworld, only known through fables and rumors.")
    print("He arrived in another town on the other side of the region, and word got to your town shortly after.")
    print("He is only after one thing: dominion over the Overworld. Now it is your duty to save your town, and your beautiful world of [insert title here] from the sinister Skeleton Lord.\n")
    
    print("You got HELL-RISER BLADES!")
    print("You got HEALING FLASK!")
    print("You got INCOMPLETE SPELLBOOK!\n")

    print("You take up your Hell-Riser Blades, a healing flask you received from an elf in the Sleeping Forest, and a spellbook that contains one page that reads 'BLAZE'.")
    print("You hear commotion outside as you finish preparing yourself for the daunting task ahead.")
    print("There's shouting of urgency and anger, screams of fear and plea!")
    print("You rush outside and see the town being set ablaze! It would seem that at no time at all, the Skeleton Lord's troops already made their way into your town.")
    print("You see in front of you a woman being terrorized by a Skeleton Soldier! You rush into action to defend her and your beloved town!\n")

    print("ENCOUNTER START!\n")
    skeleton_soldier_hp = 6
    skeleton_soldier_hp_max = 10
    skeleton_soldier_dice = 0
    skeleton_soldier_turn = False
    skeleton_soldier_defend = False
    
    print(player_name, "status:")
    print("Level:", player_lvl, "           XP:", player_xp,"/",player_xp_goal, "           HP:", player_hp,"/",player_hp_max)
    print(player_name, "has", healing_flask_charge, "HEALING FLASK uses.\n")

    print("Skeleton Soldier HP:", skeleton_soldier_hp,"/",skeleton_soldier_hp_max,"\n")

    print("This is your first encounter! These are simple turn-based battles where the goal is to get the enemy's HP down to 0 before do to yours.")
    print("Encounters are based entirely on dice rolls, where the minimum roll is 1, and the maximum roll is 6.")
    print("For this encounter, the enemy's maximum roll is only 3.")
    print("The encounter always begins by rolling dice to see whose turn is first.\n")

    while (player_dice == skeleton_soldier_dice):
        player_dice = random.randint(1,6)
        print(player_name, "dice roll:", player_dice)
        skeleton_soldier_dice = random.randint(1,3)
        print("Skeleton Soldier dice roll:", skeleton_soldier_dice)
        if (player_dice < skeleton_soldier_dice) :
            print("Skeleton Soldier goes first!\n")
            skeleton_soldier_turn = True
        elif (player_dice > skeleton_soldier_dice):
            print(player_name, "goes first!\n")
            player_turn = True

    print("Now we know who has the first turn during this encounter!")
    print("There are three actions that both you and enemies decide from: 'ATTACK', 'DEFEND', and 'USE ITEM'.")
    print("'ATTACK' is how you deal damage.") 
    print("'DEFEND' is how you reduce damage taken from an attack.")
    print("'USE ITEM' is how you use an item that you have in your inventory.")
    print("Go ahead and give it a try for yourself!") 
    print("But beware this is like a rogue-like game - for all encounters, if your HP is reduced to 0,", player_name, "will perish, and you will have to start the journey over.\n")

    while player_hp > 0 and skeleton_soldier_hp > 0:
        if player_turn == True:
            print("Choose an action:\n")
            menu_answer = int(input("1) ATTACK            2) DEFEND            3) USE ITEM\n"))
            if menu_answer == 1:
                menu_answer = int(input("1) HELL-RISER BLADES           2) INCOMPLETE SPELL-BOOK\n"))
                if menu_answer == 1:
                    if skeleton_soldier_defend == True:
                        player_dice = random.randint(1,6) - skeleton_soldier_dice
                        if player_dice < 0:
                            player_dice = 0
                        skeleton_soldier_defend = False
                    else:
                        player_dice = random.randint(1,6)
                    skeleton_soldier_hp = skeleton_soldier_hp - player_dice
                    print(player_name, "slashes with the HELL-RISER BLADES and deals", player_dice, "damage to the Skeleton Soldier.")
                    if skeleton_soldier_hp < 0:
                        skeleton_soldier_hp = 0
                    print("Skeleton Soldier HP:", skeleton_soldier_hp,"/",skeleton_soldier_hp_max,"\n")
                    player_turn = False
                    skeleton_soldier_turn = True
                else:
                    menu_answer = int(input("1) BLAZE\n"))
                    if menu_answer == 1:
                        if skeleton_soldier_defend == True:
                            player_dice = random.randint(1,6) - skeleton_soldier_dice
                            if player_dice < 0:
                                player_dice = 0
                            skeleton_soldier_defend = False
                        else:
                            player_dice = random.randint(1,6)
                        skeleton_soldier_hp = skeleton_soldier_hp - player_dice
                        print(player_name, "casts BLAZE and deals", player_dice, "damage to the Skeleton Soldier.")
                        if skeleton_soldier_hp < 0:
                            skeleton_soldier_hp = 0
                        print("Skeleton Soldier HP:", skeleton_soldier_hp,"/",skeleton_soldier_hp_max,"\n")
                        player_turn = False
                        skeleton_soldier_turn = True
            elif menu_answer == 2:
                player_defend = True
                player_dice = random.randint(1,6)
                print(player_name, "defends against the enemy's next attack.\n")
                player_turn = False
                skeleton_soldier_turn = True
            else:
                menu_answer = int(input("1) HEALING FLASK\n"))
                if menu_answer == 1:
                    if healing_flask_charge == 0:
                        print(player_name, "tried to drink from the HEALING FLASK, but realized it was empty. The enemy took that to their advantage!\n")
                    else:
                        player_dice = random.randint(1,6)
                        player_hp += player_dice
                        if player_hp > player_hp_max:
                            player_hp = player_hp_max
                        print(player_name, "drank from the HEALING FLASK and healed for", player_dice, "HP.")
                        print(player_name, "now has", player_hp, "HP.")
                        healing_flask_charge -= 1
                        print("There are", healing_flask_charge, "HEALING FLASK uses left.\n")
                    player_turn = False
                    skeleton_soldier_turn = True
        else:
            if skeleton_soldier_hp < (skeleton_soldier_hp_max / 2):
                skeleton_soldier_defend = True
                skeleton_soldier_dice = random.randint(1,3)
                print("Skeleton Soldier defends against", player_name, "'s next attack.\n")
                skeleton_soldier_turn = False
                player_turn = True
            else:
                if player_defend == True:
                    skeleton_soldier_dice = random.randint(1,3) - player_dice
                    if skeleton_soldier_dice < 0:
                        skeleton_soldier_dice = 0
                    player_defend = False
                else:
                    skeleton_soldier_dice = random.randint(1,3)
                    player_hp = player_hp - skeleton_soldier_dice
                print("Skeleton Soldier strikes with his RUSTY SWORD and deals", skeleton_soldier_dice, "damage to", player_name, ".")
                print(player_name, "HP:", player_hp,"/",player_hp_max,"\n")
                skeleton_soldier_turn = False
                player_turn = True
    
    if player_hp == 0:
        print(player_name, "was struck down by the enemy. As their vision begins to fade away, they hear the sinister and evil laugh of the Skeleton Lord.") 
        print("It has come to reality that the fate of your world is no longer in", player_name, "'s hands. It is left to the mercy of the Skeleton Lord and his plans for domination over the Overworld.")
        print("Vision fades to black, and the story of ", player_name, "unfortunately comes to an end....\n")
        exit
    else:
        print(player_name, "successfully slayed the Skeleton Soldier!\n")
        print("Congratulations on completing your first encounter!")
        print("After each encounter, you will be rewarded with XP. XP earned is determined by how high you roll your dice. For this, you roll 2 die.")
        print("If you level up after an encounter, you will be able to roll another dice to gain more HP.")
        print("The amount of XP needed to level up again will also increase.")
        print("Your HEALING FLASK also gets refilled everytime you level up.\n")
        
        player_dice = random.randint(1,12)
        print("You rolled a", player_dice,".", player_name, "gained", player_dice, "XP.\n")
        player_xp = player_xp + player_dice
        while player_xp >= player_xp_goal:
            healing_flask_charge = healing_flask_charge_max
            player_lvl += 1
            player_xp_goal += 10
            print(player_name, "leveled up and gained more power! They are now level", player_lvl,".")
            print("XP:", player_xp,"/",player_xp_goal)

            print("Roll a dice for HP increase.\n")
            player_dice = random.randint(1,6)
            player_hp_max = player_hp_max + player_dice
            player_hp = player_hp_max
            print("You rolled a", player_dice,".", player_name,"'s HP increased to", player_hp_max,".\n")
        print(player_name, "status:")
        print("Level:", player_lvl, "           XP:", player_xp,"/",player_xp_goal, "           HP:", player_hp,"/",player_hp_max)
        print(player_name, "has", healing_flask_charge, "HEALING FLASK uses.\n")
    
    print("ENCOUNTER COMPLETE!\n")


            




    



                    
                        
            
        
            



