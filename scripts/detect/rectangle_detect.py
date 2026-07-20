"""
矩形检测

API:
    image.find_rects()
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


        rects = img.find_rects(
            threshold=10000
        )


        for rect in rects:

            img.draw_rect(
                rect.rect(),
                color=image.COLOR_RED
            )


        disp.show(img)



if __name__ == "__main__":
    main()
