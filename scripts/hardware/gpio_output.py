"""
功能: 控制 GPIO 输出高低电平
使用模块: maix.gpio, maix.pinmap, maix.err, maix.time, maix.app
对应文档: references/hardware/gpio.md
适用硬件: MaixCAM / MaixCAM-Pro
"""

from maix import app, err, gpio, pinmap, time


PIN_NAME = "A19"
GPIO_NAME = "GPIOA19"

err.check_raise(pinmap.set_pin_function(PIN_NAME, GPIO_NAME), "set pin failed")
led = gpio.GPIO(GPIO_NAME, gpio.Mode.OUT)

while not app.need_exit():
    led.toggle()
    time.sleep_ms(500)
