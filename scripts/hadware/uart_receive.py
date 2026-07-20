"""
MaixCAM UART Receive Demo

功能:
    UART接收数据
"""


from maix import uart



def main():

    device = uart.UART(
        "/dev/ttyS0",
        115200
    )


    while True:

        data = device.read()


        if data:

            print(
                data
            )



if __name__ == "__main__":
    main()