import pyautogui
import pydirectinput
import time



time.sleep(1.5)

pydirectinput.move(100, 0, relative=True)

pydirectinput.keyDown('ctrl')

pydirectinput.keyDown('d')
time.sleep(0.3)
pydirectinput.keyUp('d')


time.sleep(0.05)



pydirectinput.press('1') # buiilding the first wall


for i in range(4):
    pydirectinput.press('space')
    pydirectinput.rightClick()

pydirectinput.keyDown('w')
time.sleep(0.7)
pydirectinput.keyUp('w')


for i in range(1):
    pydirectinput.press('1') 
    pydirectinput.rightClick()

    pydirectinput.press('4') 
    pydirectinput.rightClick()

    pydirectinput.press('1') 
    pydirectinput.rightClick()

    pydirectinput.keyDown('w')
    time.sleep(0.7)
    pydirectinput.keyUp('w')

for i in range(1):
    pydirectinput.press('1') 
    for i in range(3):
        pydirectinput.rightClick()

    pydirectinput.keyDown('w')
    time.sleep(0.7)
    pydirectinput.keyUp('w')

pydirectinput.press('2')
for i in range(3):
    pydirectinput.rightClick()

for _ in range(6):
    pydirectinput.move(100, 0, relative=True)
    time.sleep(0.01)








for i in range(2):
    pydirectinput.press('1')
    pydirectinput.keyDown('w')
    time.sleep(0.7)
    pydirectinput.keyUp('w')
    for i in range(1):
        for i in range(3):
            pydirectinput.rightClick()

        pydirectinput.keyDown('w')
        time.sleep(0.7)
        pydirectinput.keyUp('w')

    for i in range(1):
        pydirectinput.press('1') 
        pydirectinput.rightClick()

        pydirectinput.press('4') 
        pydirectinput.rightClick()

        pydirectinput.press('1') 
        pydirectinput.rightClick()

        pydirectinput.keyDown('w')
        time.sleep(0.7)
        pydirectinput.keyUp('w')

    pydirectinput.press('1')
    for i in range(1):
        for i in range(3):
            pydirectinput.rightClick()

        pydirectinput.keyDown('w')
        time.sleep(0.7)
        pydirectinput.keyUp('w')
        


    pydirectinput.press('2')
    for i in range(3):
        pydirectinput.rightClick()

    for _ in range(6):
        pydirectinput.move(100, 0, relative=True)
        time.sleep(0.01)



pydirectinput.press('1') #building the last wall and a door frame
pydirectinput.keyDown('w')
time.sleep(0.7)
pydirectinput.keyUp('w')
for i in range(1):
    for i in range(4):
        #pydirectinput.press('space')
        pydirectinput.rightClick()

    pydirectinput.keyDown('w')
    time.sleep(0.7)
    pydirectinput.keyUp('w')

pydirectinput.moveRel(0, -125, relative=True)

for i in range(4):
    pydirectinput.rightClick()

pydirectinput.keyDown('w')
time.sleep(1.5)
pydirectinput.keyUp('w')

pydirectinput.moveRel(0, 125, relative=True)

pydirectinput.press('2')
for i in range(3):
    pydirectinput.rightClick()







#building the roof

pydirectinput.keyDown('w')
time.sleep(1.5)
pydirectinput.keyUp('w')

pydirectinput.press('3')

pydirectinput.keyDown('s')
time.sleep(0.5)
pydirectinput.keyUp('s')

pydirectinput.press('space')
pydirectinput.rightClick()

pydirectinput.move(0, -75, relative=True)


for i in range(5):
    pydirectinput.rightClick()
    pydirectinput.keyDown('s')
    time.sleep(0.7)
    pydirectinput.keyUp('s')



    for i in range(4):
        pydirectinput.keyDown('s')
        time.sleep(0.7)
        pydirectinput.keyUp('s')
        pydirectinput.rightClick()

    pydirectinput.keyDown('w')
    time.sleep(3.5)
    pydirectinput.keyUp('w')

    pydirectinput.keyDown('s')
    time.sleep(0.7)
    pydirectinput.keyUp('s')

    pydirectinput.keyDown('d')
    time.sleep(0.7)
    pydirectinput.keyUp('d')

    pydirectinput.rightClick()

    pydirectinput.keyDown('d')
    time.sleep(0.1)
    pydirectinput.keyUp('d')









#pydirectinput.press('1')
#pydirectinput.keyDown('w')
#time.sleep(0.7)
#pydirectinput.keyUp('w')
#for i in range(3):
#    for i in range(4):
#        pydirectinput.press('space')
#        pydirectinput.rightClick()

#    pydirectinput.keyDown('w')
#    time.sleep(0.7)
#    pydirectinput.keyUp('w')

#pydirectinput.press('2')
#for i in range(3):
    #pydirectinput.rightClick()
