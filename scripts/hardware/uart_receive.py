"""
功能: 通过 UART 接收数据
使用模块: maix.uart, maix.time, maix.app
对应文档: references/hardware/uart.md
适用硬件: MaixCAM / MaixCAM-Pro
"""

from maix import app, time, uart


BAUDRATE = 115200

devices = uart.list_devices()
ser = uart.UART(devices[0], BAUDRATE)

while not app.need_exit():
    data = ser.read(timeout=20)
    if data:
        print("recv:", data)
    time.sleep_ms(20)

ser.close()
