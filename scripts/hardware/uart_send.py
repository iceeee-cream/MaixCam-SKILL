"""
功能: 通过 UART 周期发送数据
使用模块: maix.uart, maix.time, maix.app
对应文档: references/hardware/uart.md
适用硬件: MaixCAM / MaixCAM-Pro
"""

from maix import app, time, uart


BAUDRATE = 115200

devices = uart.list_devices()
ser = uart.UART(devices[0], BAUDRATE)

while not app.need_exit():
    ser.write_str("hello maixcam\n")
    time.sleep_ms(1000)

ser.close()
