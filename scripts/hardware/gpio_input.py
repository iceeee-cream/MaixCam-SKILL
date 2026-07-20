"""
功能: 读取 GPIO 输入电平
使用模块: maix.gpio, maix.pinmap, maix.err, maix.time, maix.app
对应文档: references/hardware/gpio.md
适用硬件: MaixCAM / MaixCAM-Pro
"""

from maix import app, err, gpio, pinmap, time


PIN_NAME = "A19"
GPIO_NAME = "GPIOA19"

err.check_raise(pinmap.set_pin_function(PIN_NAME, GPIO_NAME), "set pin failed")
key = gpio.GPIO(GPIO_NAME, gpio.Mode.IN)

while not app.need_exit():
    print("gpio:", key.value())
    time.sleep_ms(200)
