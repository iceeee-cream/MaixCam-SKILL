"""
MaixCAM AprilTag Detection Demo

功能:
    AprilTag识别

API:
    image.find_apriltags()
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


        tags = img.find_apriltags()


        for tag in tags:

            img.draw_rect(
                tag.rect(),
                color=image.COLOR_RED
            )


            print(
                "id:",
                tag.id()
            )


        disp.show(img)



if __name__ == "__main__":
    main()
