import random 
import time

print('Are you ready for an exciting battle?')
input('Press Enter to begin')

élet = 100
ellenség_élet = 100

while élet > 0 and ellenség_élet > 0:
    támadás = random.randint(10, 30)
    ellenség_élet -= támadás
    print(f'You attacked and dealt {támadás} damage! Enemy HP: {ellenség_élet}')
    time.sleep(1)

    if ellenség_élet <= 0:
        print('Congratulations, you defeated the enemy!')
        break

    ellenség_támadás = random.randint(10, 30)
    élet -= ellenség_támadás
    print(f'The enemy attacked you and dealt {ellenség_támadás} damage! Your HP: {élet}')
    time.sleep(1)

    if élet <= 0:
        print('You lost. Try again!')
