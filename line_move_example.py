from utime import sleep
from AnalogSensor import AnalogSensor
from hcsr04 import HCSR04
leftSens = AnalogSensor(28)
rightSens = AnalogSensor(27)
sonic = HCSR04(14,15)

from MotorTrain_L9110 import MotorTrain_L9110
bot = MotorTrain_L9110 (7, 8, 5, 6)



def line_move(pwr, kp):
    bot.p_move(leftSens.read() - rightSens.read(), pwr, kp)
    
def line_move_to_cross(pwr, kp):
    while 1:
        bot.p_move(leftSens.read() - rightSens.read(), pwr, kp)
        if leftSens.read() >= 40 and rightSens.read() >= 40:
            bot.stop()
            break
                
    
def line_move_to_tower(dist, pwr, kp):
    while 1:
        line_move(pwr, kp)
        if sonic.read() < dist:
            bot.stop()
            break
    sleep(1)
        
def move_to_line(left_pwr, right_pwr, sensor):
    bot.move(left_pwr, right_pwr)
    while sensor.read() < 50:
        pass
    bot.stop()
    

#move_to_line(80, 40, rightSens)
move_to_line(40, 80, leftSens)
''' 
def main():
    try:
        #line_move_to_tower(20, 100, 2.68)
        line_move_to_cross(100, 2.68)
        bot.move(100, 100, 0,5)
        line_move_to_cross(100, 2.68)
    finally:
        bot.stop()
        
       
if __name__ == '__main__':
    main()'''