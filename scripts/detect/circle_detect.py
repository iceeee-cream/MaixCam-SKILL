"""
圆检测

API:
    image.find_circles()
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


        circles = img.find_circles()


        for c in circles:

            img.draw_circle(
                c.x(),
                c.y(),
                c.r(),
                color=image.COLOR_RED
            )


        disp.show(img)



if __name__ == "__main__":
    main()
