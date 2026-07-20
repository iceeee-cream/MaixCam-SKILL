"""
MaixCAM UART Send Demo

功能:
    UART发送数据

用途:
    向STM32等MCU发送视觉结果


API:
    maix.uart
"""


from maix import uart
import time



def main():

    device = uart.UART(
        "/dev/ttyS0",
        115200
    )


    while True:

        msg = "maixcam\r\n"


        device.write(
            msg.encode()
        )


        time.sleep(1)



if __name__ == "__main__":
    main()