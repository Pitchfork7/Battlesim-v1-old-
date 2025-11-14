import random
import time

def skillmake():
    #just an intro to skill making
    print("Welcome to make a skill")
    print("This feature is in alpha!")
    #gets the values for the skill
    skillrandom1 = int(input("first number for random"))
    skillrandom2 = int(input("2nd number for random"))
    nameskill = input("skill name")
    #-print("0: none")
    #-print("1: damage buff")
    #-print("2: stamina buff")
    #-print("3: health buff")
    #-print("4: dodge chance")
    #-print("5: health drain")
    #-print("6: stun attack")
    #-print("7: multiple strikes")
    #-print("8: retaliation")
    #-skillfeature = input("chose a skill feature")
    #makes the code for the skill
    print("your code for this skill:", nameskill, skillrandom1, skillrandom2)

#functions
def player1():
    #list varibles gonna use
    global damage1
    global stamina1
    global health1
    global health2
    #get the player option of what to do
    option1 = int(input("1:attack   2:heal   3:rest   4:skill"))
    #check if stamina is too low; if is fighter rests
    if stamina1 <= 1:
        stamina1 += 30
        print(name1, "rests to gain", 30, "stamina for a total of", stamina1) 
    else:
        #options for fighter turn
        #attack
        if option1 == 1:
            attack1 = random.randint(1, damage1)
            stamina1 -= attack1
            health2 -= attack1
            print(name1, "attacks", name2, "for", attack1, "damage" )
        #heal
        if option1 == 2:
            health1 += health1 - health1/2
            print(name1, "heals with a total of", health1)
        #rest
        if option1 == 3:
            stamina1 += stamina1 - stamina1/2
            print(name1, "rests and now has", stamina1, "stamina")
        if option1 == 4:
            if useskill1 == 1:
                print(name1, "uses", skillname11,)
                attack1 = random.randint(random11, random21)
                stamina1 -= attack1
                health2 -= attack1
            else:
                attack1 = random.randint(1, damage1)
                stamina1 -= attack1
                health2 -= attack1
                print(name1, "attacks", name2, "for", attack1, "damage" )
def player2():
    #list varibles gonna use
    global damage2
    global stamina2
    global health2
    global health1
    #get the player option of what to do
    option2 = int(input("1:attack   2:heal   3:rest   4:skill"))
    #check if stamina is too low; if is fighter rests
    if stamina2 <= 1:
        stamina2 += 30
        print(name2, "rests to gain", 30, "stamina for a total of", stamina2) 
    else:
        #options for fighter turn
        #attack
        if option2 == 1:
            attack2 = random.randint(1, damage2)
            stamina2 -= attack2
            health1 -= attack2
            print(name2, "attacks", name1, "for", attack2, "damage" )
        #heal
        if option2 == 2:
            health2 += health2 - health2/2
            print(name2, "heals with a total of", health2)
        #rest
        if option2 == 3:
            stamina2 += stamina2 - stamina2/2
            print(name1, "rests and now has", stamina1, "stamina")
        if option2 == 4:
            if useskill2 == 1:
                print(name2, "uses", skillname12,)
                attack2 = random.randint(random12, random22)
                stamina2 -= attack2
                health1 -= attack2
            else:
                attack2 = random.randint(1, damage2)
                stamina2 -= attack2
                health1 -= attack2
                print(name2, "attacks", name1, "for", attack2, "damage" )

def fighter1():
    #list varibles gonna use
    global damage1
    global stamina1
    global health1
    global health2
    #get the player option of what to do
    option1 = random.randint(1,4)
    #check if stamina is too low; if is fighter rests
    if stamina1 <= 1:
        stamina1 += 30
        print(name1, "rests to gain", 30, "stamina for a total of", stamina1) 
    else:
        #options for fighter turn
        #attack
        if option1 == 1:
            attack1 = random.randint(1, damage1)
            stamina1 -= attack1
            health2 -= attack1
            print(name1, "attacks", name2, "for", attack1, "damage" )
        #heal
        if option1 == 2:
            health1 += health1 - health1/2
            print(name1, "heals with a total of", health1)
        #rest
        if option1 == 3:
            stamina1 += stamina1 - stamina1/2
            print(name1, "rests and now has", stamina1, "stamina")
        if option1 == 4:
            if useskill1 == 1:
                print(name1, "uses", skillname11,)
                attack1 = random.randint(random11, random21)
                stamina1 -= attack1
                health2 -= attack1
            else:
                attack1 = random.randint(1, damage1)
                stamina1 -= attack1
                health2 -= attack1
                print(name1, "attacks", name2, "for", attack1, "damage" )
def fighter2():
    #list varibles gonna use
    global damage2
    global stamina2
    global health2
    global health1
    #get the player option of what to do
    option2 = random.randint(1,4)
    #check if stamina is too low; if is fighter rests
    if stamina2 <= 1:
        stamina2 += 30
        print(name2, "rests to gain", 30, "stamina for a total of", stamina2) 
    else:
        #options for fighter turn
        #attack
        if option2 == 1:
            attack2 = random.randint(1, damage2)
            stamina2 -= attack2
            health1 -= attack2
            print(name2, "attacks", name1, "for", attack2, "damage" )
        #heal
        if option2 == 2:
            health1 += health1 - health1/2
            print(name1, "heals with a total of", health1)
        #rest
        if option2 == 3:
            stamina2 += stamina2 - stamina2/2
            print(name2, "rests and now has", stamina2, "stamina")
        if option2 == 4:
            if useskill2 == 1:
                print(name2, "uses", skillname12,)
                attack2 = random.randint(random12, random22)
                stamina2 -= attack2
                health1 -= attack2
            else:
                attack2 = random.randint(1, damage2)
                stamina2 -= attack2
                health1 -= attack2
                print(name2, "attacks", name1, "for", attack2, "damage" )

#intro
print("BATTLE SIMULATOR v1")
print("")
print("Battle Simulator simulates 1v1's between anyone you wish. When typing yes type: yes")
print("")
print("This game was made in python by two developers")
print("")
print("Credits: Knights of Dev and Leapold von dumbass")
print("")
#menu
print("start: start simulator")
#print("skill: make a custom skill")
menu =  input("pick an option")
#start/make characters
if menu == "start":
    useskill1 = 0
    useskill2 = 0
    print("starting")
    print("")
    print("Fighter 1")
    name1 = input("name")
    damage1 = int(input("damage(1-99)"))
    stamina1 = int(input("stamina(1-99)"))
    health1 = int(input("health(1-99)"))
    maxhealth1 = health1
    if input("Do you want to use a custom skill (yes/no)") == "yes":
        fighter1code = input("copy code in")
        fighter1codelist = fighter1code.split()
        print(fighter1codelist)
        #working here rn
        skillname11 = fighter1codelist[0]
        random11 = int(fighter1codelist[1])
        random21 = int(fighter1codelist[2])
        skillfeature11 = int(fighter1codelist[3])
        useskill1 = 1
    else:
        print("continuing")
        useskill1 = 0
    if health1 < 1:
        print("Redo program")
        quit()
    print("")
    print("Fighter 2")
    name2 = input("name")
    damage2 = int(input("damage(1-99)"))
    stamina2 = int(input("stamina(1-99)"))
    health2 = int(input("health(1-99)"))
    maxhealth2 = health2
    if health2 < 1:
        print("Redo program")
        quit()
    if input("Do you want to use a custom skill (yes/no)") == "yes":
        fighter2code = input("copy code in")
        fighter2codelist = fighter2code.split()
        print(fighter2codelist)
        skillname12 = fighter2codelist[0]
        random12 = int(fighter2codelist[1])
        random22 = int(fighter2codelist[2])
        skillfeature12 = int(fighter2codelist[3])
        useskill2 = 1
    else:
        print("continuing")
        useskill2 = 0
    fightercontrol1 = input("Do you wish to control fighter 1? (yes/no)")
    fightercontrol2 = input("Do you wish to control fighter 2? (yes/no)")
    starter = 1
else:
    print("Not an option!, Please restart code!")
    starter = 0
#skill make call
#if menu == "skill":
    #skillmake()
    #exit()
#turns
while starter == 1:
    who = random.randint(1, 2)
    if who == 1:
        if fightercontrol1 == "yes":
            player1()
        else:
            fighter1()
        time.sleep(2)
        if fightercontrol2 == "yes":
            player2()
        else:
            fighter2()
    else:
        if fightercontrol2 == "yes":
            player2()
        else:
            fighter2()
        time.sleep(2)
        if fightercontrol1 == "yes":
            player1()
        else:
            fighter1()
    print(name1, health1)
    print(name2, health2)
    if health1 <= 0:
        print(name2, "WINS!")
        exit()
    if health2 <= 0:
        print(name1, "WINS!")
        exit()
    
    
    
    if input("continue?") == "yes":
        print("continuing")
    else:
        exit()












