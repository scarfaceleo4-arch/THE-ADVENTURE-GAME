#===========Adventure game===========.py

#title card
border_char = '░'
BOLD_YELLOW_ON_BLACK = '\033[1;33;40m'
RESET = '\033[0m'
title = 'QUEST FOR THE PILL'
width = len(title) 
border_line = border_char * width

#INDENTATION SEQ
terminal = 80
box_width = width 
left_margin = (terminal - box_width) // 2
indent = ' ' * left_margin

#user intro output
print(indent + border_line + border_line + border_line)
print(indent + border_line + BOLD_YELLOW_ON_BLACK + title + RESET + border_line)
print(indent + border_line + border_line + border_line)

#TYPING DELAY EFFECT
import sys
import time
import random # Optional: for a more natural, random delay

def slow_print(text, delay=0.05):
    for character in text:
        sys.stdout.write(character)
        sys.stdout.flush() # Forces the character to be displayed immediately
        time.sleep(delay) # Pauses for a short duration
    print() # Print a final newline character after the text is done

print("The adventure begins...")
slow_print(indent + "You have woken up in a mysterious maze.", 0.05)
slow_print(indent + "The building has 5 levels and you need to escape!", 0.03)

slow_print(indent + "Watch out for traps......but if you dont,worry not for it will be your last ", random.uniform(0.01, 0.1))
slow_print(indent + 'Muehehehehehehehehehhehhehehehe......ni mbaya......',random.uniform(0.01, 0.05))

#show the character
game_char_input = ['👨', '👩']
gender = {
'Male' : '👨',
'Female' : '👩'
}
 #User character
game_char_input = (indent + '''Choose a character:\n(A)Male   (B)Female____''')

#SORRY FOR THE WAIT ....ANSII COLOR CODE
## Define color and style constants for readability
# Styles: 0=Normal, 1=Bold, 4=Underline
# Foreground colors: 30=Black, 31=Red, 32=Green, 33=Yellow, 34=Blue, 35=Magenta, 36=Cyan, 37=White
# Background colors: 40=Black, 41=Red, 42=Green, 43=Yellow, 44=Blue, 45=Magenta, 46=Cyan, 47=White
# Reset code: \033[0m

BOLD_ITALIC_MAGENTA_ON_BLACK = '\033[1;2;35;40m'
RESET = '\033[0m'

if game_char_input == 'A':
    print(indent + BOLD_ITALIC_MAGENTA_ON_BLACK + f'You have chosen Alex....{gender['Male']}')
elif game_char_input == 'B' :
    print(indent + f'You have chosen Alexa.....{gender['Female']}')
else:
    print(indent + 'Please choose one character or leave 👉🚪')

#indentation update
import random
import time

def slow_print(message, delay):
    for char in message:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

random_indent_length = random.randint(0,14)
indent = ' ' * random_indent_length 

#SHOW PLAYER HEALTH
slow_print(indent + 'You have received 100%  health\n Please take care of your HP ', 0.05)

#HP architecture
HP = 100  #Please note this is what the start of the game hp te character should have at the start
current = '█' * (HP//10) 
decrease = '█' * (10 -(HP//10))

BOLD_YELLOW_ON_BLACK = '\033[1;33;40m'
BOLD_ITALIC_MAGENTA_ON_BLACK = '\033[1;2;35;40m'
BOLD_GREEN_ON_BLACK = '\033[1;32;40m'
BOLD_RED_ON_BLACK = '\033[1;31;40m'
RESET = '\033[0m'

print(indent + BOLD_YELLOW_ON_BLACK + 'HP' + RESET + BOLD_GREEN_ON_BLACK + current + RESET + BOLD_RED_ON_BLACK + decrease + RESET)


#design for welcome card
size = 10  # Total height and width of the box
for i in range(size):
    count = (size - i)
    print( '🟣' * count + '' * i )

print(indent + BOLD_RED_ON_BLACK + '''You are at the lowest level of the building and this building constists of five floors...
      You have to find five power pills that will help you escape from the traps''')



