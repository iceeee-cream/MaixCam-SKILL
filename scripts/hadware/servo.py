"""
MaixCAM PWM Servo Demo

功能:
    PWM控制舵机

用途:

- 舵机控制
- 电机控制
"""


from maix import pwm
import time



def main():

    servo = pwm.PWM(
        0,
        50
    )


    while True:


        servo.duty(
            7.5
        )


        time.sleep(1)



if __name__ == "__main__":
    main()