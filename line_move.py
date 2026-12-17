from utime import *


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

def line_move_time(pwr, kp, ms):
    currtime = ticks_ms()
    while 1:
        line_move(pwr, kp)
        if ticks_diff(ticks_ms(), currtime) > ms:
            break
    bot.stop()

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


def line_move_to_object_or_time(error, pwr, kp, dist, prd):
    currtime = ticks_ms()
    while 1:
        bot.p_move(error, pwr, kp)
        distance = sonic.read()
        if 5 < distance and distance < dist:
            break
        if leftSens.read() > 43 and rightSens.read() > 43:
            break
        if ticks_diff(ticks_ms(), currtime) > prd and prd > 0:
            break
    bot.stop()
line_move_to_object_or_time(30 - rightSens.read(), 70, 2, 20, 5000)


def around_the_tower():
    bot.move(0, 50, 2)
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
        line_move_to_object_or_time
            
        
    finally:
        bot.stop()
    
    
    
    
if __name__ == '__main__':
    main()
