# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define d = Character("Dr. Mars")
define mc = Character("You")
define q = Character("???")
# define ? = Character("[Noel's name of choice]")
define m = Character("Mintlien")
define k = Character("Kyoki")
define c = Character("Citrust")
define v = Character("Voidlien")

# The game starts here.
label start:
    stop music fadeout 1.0
    scene bg block

########################################################################################
###############      PROLOGUE
########################################################################################
    pause 3
    q "Are you ready?"
    mc "Err.. yes...? What exactly is this?"
    q "My dear friend, this is SCIENCE!"
    q "Never before in history has such technology been produced! 
    It is the culmination of years of research and innovation!"
    q "Our Mars Blaster 3 turns anything around you into a human just like you, friend. 
    You're lucky I selected you for such an momentous occasion. Take a gander, will you?"
    
    scene bg testroom with Dissolve(1.0)

    "Dr. Mars is looking at me with expecting eyes."
    "I didn't sign up for this at all... but I guess it's better than fetching coffee for my supervisors."
    "I shift my gaze to the looming presence behind me."
    "The.. \"Blaster\" is huge. It takes up most of the room. 
    Strange noises are emanating from it, and suddenly I'm not too sure about this whole thing."

    d "Whaddya think, pal? You'll be operating it, so I hope you like it."

    mc "Is this thing safe to operate...?"

    d "Of course not!"
    d "That's why I'm using you ☺"

    mc "{i}What?!{/i} ...What do you mean by that?!"

    d "The radiation you'll be exposed to operating the machine is quite intense, so it should knock
    some years off your life. But let's be honest... you're not doing anything worthwhile past eighty anyway, right?"
    
    mc "No, no! I don't agree. Choose someone else!"
    
    d "No can do, friend! You signed away all rights to your livelihood when you became an intern. Now, you won't even feel it for the next few months, so relax!!
    You're stressing me out too, you know."
    "There's no way this is legal..."
    d "{b}ANDY!{/b} This lovely person over here needs some persuasion."
    d "What did you say your name was again, pal?"

    # name input
    $ pname = renpy.input("Enter your name:")
    $ pname = pname.strip()
    if pname == "":
        $ pname = "Inv"

    mc "You don't even know my name..?!"
    mc "It's [pname]... but like I said, I didn't sign up for this!"
    "Suddenly, I feel something stab itself into my rear end. What in the world is happening?!"
    "As I turn my head to gauge what assaulted me, I see small forms through the observation window showing the testing chamber."
    "There are four of them, and they're small and colorful... almost like scoops of ice cream."
    "Before I fully comprehend the figure behind me, I feel a wave of tingling sensations wash over my body..."
    
    scene bg block with Dissolve(1.5)

    "Suddenly, following Dr. Mars's instructions doesn't seem so bad anymore."
    "I begin to consider heading towards the Mars Blaster, and suddenly I'm there."

    d "There we go, [pname]! Now, the ray is already directed toward the window, so just flip that
    large green switch to turn it on."
    pause 1.0
    d "{i}Hey!{/i} Careful with pulling it, yeah?! That switch alone costs a hundred bucks!"
    d "Now, let's see if this thing works... It's still in beta, so who knows what the end result
    might be. How exciting!"
    
    "My mind a haze, I struggle to understand any of the woman's instructions. 
    Still, I find my arm hovering over a large, glowing button."
    
    pause 1.0
    d "Okay, press it now!! Andy, let's get outta here!"

    "I press the button."
    scene bg white with Dissolve(0.6)
    "Before I know it, a blinding flash of light engulfs the room. 
    A small part of my mind feels as if I shouldn't be here."

    scene bg block with Dissolve(1.0)
    "Ah... My mind is really spinning now..."
    "I think I hear people walking inside..."

    q "Holy... ANDY! THIS IS WONDERFUL!"
    q "{i}Uh... Yeah...{/i}"
    q "{i}Why do they look so... cartoonish?{/i}"
    q "I trained the blaster's AI off of anime girls."

    "I can't stay awake any longer... I think I'm going to..."

    scene bg block with Dissolve(1.0)
    
    # This ends the game.
    return
