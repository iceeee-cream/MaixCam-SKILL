"""
MaixCAM GPIO Input Demo

功能:
    GPIO输入读取
"""


from maix import gpio



def main():

    key = gpio.GPIO(
        7,
        gpio.Mode.IN
    )


    while True:

        value = key.value()


        print(
            value
        )



if __name__ == "__main__":
    main()