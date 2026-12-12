from utime import sleep

from AnalogSensor import AnalogSensor
leftSens = AnalogSensor(28)
rightSens = AnalogSensor(27)

from hcsr04 import HCSR04
sonic = HCSR04(14,15)

while 1:
    sleep(0.5)
    dist = sonic.read()
    print(leftSens.read(), rightSens.read(), dist)
