import random
import time
input('Press Enter to begin')

print('Made by Timót')
gép = random.choice([
    'Are you ready for an exciting battle?',
    'Shall the fight begin?',
    'Are you prepared for the battle?',
    'Shall we start the fight?',
    'Are you ready for the clash?'
])
print(gép)

def rpg_turbo():
    elet = 100
    ellenseg_elet = 100

    while elet > 0 and ellenseg_elet > 0:

        def matek_feladat():
            a = random.randint(1, 10)
            b = random.randint(1, 10)
            helyes_valasz = a + b

            start = time.time()
            valasz = int(input(f'What is {a} + {b}? '))

            if time.time() - start > 10:
                print("Too slow!")
                return False

            return valasz == helyes_valasz

        if matek_feladat():
            print('Correct answer! You attack!')
            tamadas = random.randint(10, 30)
            ellenseg_elet -= tamadas
            print(f'You attacked and dealt {tamadas} damage! Enemy HP: {ellenseg_elet}')
        else:
            print('Wrong answer! The enemy attacks!')
            ellenseg_tamadas = random.randint(10, 30)
            elet -= ellenseg_tamadas
            print(f'The enemy attacked you and dealt {ellenseg_tamadas} damage! Your HP: {elet}')

        time.sleep(1)

        if ellenseg_elet <= 0:
            print('Congratulations, you defeated the enemy!')
            break

        if elet <= 0:
            print('You lost. Try again!')
            break

    input('Press Enter to restart')
    rpg_turbo()

# Start program
rpg_turbo()
