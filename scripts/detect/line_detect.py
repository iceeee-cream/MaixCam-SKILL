"""
MaixCAM Line Detection Demo

功能:
    检测图像中的直线

API:
    image.find_lines()

对应文档:
    references/vision/image.md
    references/vision/tracking.md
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


        lines = img.find_lines(
            threshold=1000
        )


        for line in lines:

            img.draw_line(
                line.x1(),
                line.y1(),
                line.x2(),
                line.y2(),
                color=image.COLOR_RED,
                thickness=3
            )


        disp.show(img)



if __name__ == "__main__":
    main()
