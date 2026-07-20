"""
MaixCAM GPIO Output Demo

功能:
    GPIO输出控制


应用:

- LED
- 外部控制信号
"""


from maix import gpio



def main():

    pin = gpio.GPIO(
        7,
        gpio.Mode.OUT
    )


    while True:

        pin.value(
            1
        )


if __name__ == "__main__":
    main()