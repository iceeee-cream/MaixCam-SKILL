"""
MaixCAM Edge Detection Demo

功能:
    图像边缘检测

API:
    image.find_edges()
"""


from maix import camera
from maix import display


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


        img = img.find_edges()


        disp.show(img)



if __name__ == "__main__":
    main()
