from utime import sleep

from AnalogSensor import AnalogSensor
leftSens = AnalogSensor(28)
rightSens = AnalogSensor(27)

from hcsr04 import HCSR04
sonic = HCSR04(14,15)

from MotorTrain_L9110 import MotorTrain_L9110
bot = MotorTrain_L9110 (7, 8, 5, 6)
#bot.reverse()


def line_move(pwr, kp):
    bot.p_move(leftSens.read() - rightSens.read(), pwr, kp)


def line_move_to_cross(pwr, kp):
    while 1:
        line_move(pwr, kp)
        if leftSens.read() > 43 and rightSens.read() > 43:
            break
    bot.stop()
 
 
def move_to_line(left_pwr, right_pwr, sensor):
    bot.move(left_pwr, right_pwr)
    while 1:
        if sensor.read() > 43: break
            
    bot.stop()


def line_move_to_tower(dist, pwr, kp):
    while 1:
        line_move(pwr, kp)
        distance = sonic.read()
        if 5 < distance and distance < dist:
            break
    bot.stop()
    
    
def around_the_tower():
    ...
    
    
def unknown_start():  
    while 1:
        line_move(50,1)
        if leftSens.read() > 43 and rightSens.read() > 43:
            break
        distance = sonic.read()
        if 5 < distance < 50:
            around_the_tower()
            break

def main():
    try:
        # Поместить сюда основной код движения
        
        
    finally:
        bot.stop()
    
    
    
    
if __name__ == '__main__':
    main()
