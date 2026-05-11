import random 
import time
print('Felkészültél egy izgalmas harcra?')
input('Nyomj entert a kezdéshez')
élet=100
ellenség_élet=100
while élet > 0 and ellenség_élet > 0:
    támadás = random.randint(10, 30)
    ellenség_élet -= támadás
    print(f'Támadtál és {támadás} sebzést okoztál! Ellenség élete: {ellenség_élet}')
    time.sleep(1)
    if ellenség_élet <= 0:
        print('Gratulálok, legyőzted az ellenséget!')
        break
    ellenség_támadás = random.randint(10, 30)
    élet -= ellenség_támadás
    print(f'Az ellenség megtámadott és {ellenség_támadás} sebzést okozott! Te életed: {élet}')
    time.sleep(1)
    if élet <= 0:
        print('Sajnos vesztettél. Próbáld újra!')