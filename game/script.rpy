# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define d = Character("Dr. Mars")
define mc = Character("Inv")
define q = Character("???")
# define ? = Character("[Noel's name of choice]")
define m = Character("Mintlien")
define k = Character("Kyoki")
define c = Character("Citrust")
define v = Character("Voidlien")


# The game starts here.
label start:
    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.
    stop music fadeout 2.0
    
    scene bg block
    pause 1.0
    scene bg lab with dissolve


    "I'm Toby. I like to play and draw."

    "What do you like to do, Player?"

    # This ends the game.

    return
