import random
import time
input('Nyomj entert a kezdéshez')

print('Made by Timót')
gép = random.choice(['Felkészültél egy izgalmas harcra?','Mehet a harc?','Készen állsz a harcra?','Indulhat a harc?','Készen állsz a csatára?'])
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
            valasz = int(input(f'Mennyi {a} + {b}? '))

            if time.time() - start > 10:
                print("Túl lassú voltál!")
                return False

            return valasz == helyes_valasz

        if matek_feladat():
            print('Helyes válasz! Támadsz!')
            tamadas = random.randint(10, 30)
            ellenseg_elet -= tamadas
            print(f'Támadtál és {tamadas} sebzést okoztál! Ellenség élete: {ellenseg_elet}')
        else:
            print('Helytelen válasz! Az ellenség támad!')
            ellenseg_tamadas = random.randint(10, 30)
            elet -= ellenseg_tamadas
            print(f'Az ellenség megtámadott és {ellenseg_tamadas} sebzést okozott! Te életed: {elet}')

        time.sleep(1)

        if ellenseg_elet <= 0:
            print('Gratulálok, legyőzted az ellenséget!')
            break

        if elet <= 0:
            print('Sajnos vesztettél. Próbáld újra!')
            break

    input('Nyomj entert az újraindításhoz')
    rpg_turbo()  # <-- újraindítás

# Program indítása
rpg_turbo()
