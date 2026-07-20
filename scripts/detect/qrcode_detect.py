"""
MaixCAM QRCode Detection Demo

功能:
    二维码识别

API:
    image.find_qrcodes()
"""


from maix import camera
from maix import display
from maix import image


CAMERA_WIDTH = 320
CAMERA_HEIGHT = 240


def main():

    cam = camera.Camera(
        CAMERA_WIDTH,
        CAMERA_HEIGHT
    )


    disp = display.Display()


    while True:

        img = cam.read()


        codes = img.find_qrcodes()


        for code in codes:

            img.draw_rect(
                code.rect(),
                color=image.COLOR_GREEN
            )


            print(
                code.payload()
            )


        disp.show(img)



if __name__ == "__main__":
    main()
