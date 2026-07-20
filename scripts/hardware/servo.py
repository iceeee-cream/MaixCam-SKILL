"""
功能: 使用 PWM 控制舵机角度
使用模块: maix.pwm, maix.pinmap, maix.err, maix.time, maix.app
对应文档: references/hardware/pwm.md
适用硬件: MaixCAM / MaixCAM-Pro
"""

from maix import app, err, pinmap, pwm, time


PIN_NAME = "A19"
PWM_ID = 7

err.check_raise(pinmap.set_pin_function(PIN_NAME, "PWM{}".format(PWM_ID)), "set pinmap failed")
servo = pwm.PWM(PWM_ID, freq=50, duty=7.5, enable=True)

while not app.need_exit():
    servo.duty(5)
    time.sleep_ms(800)
    servo.duty(10)
    time.sleep_ms(800)

servo.close()
