"""
绘制线段
"""


from maix import camera
from maix import display
from maix import image



def main():

    cam = camera.Camera(
        640,
        480
    )

    disp = display.Display()


    while True:

        img = cam.read()


        img.draw_line(
            20,
            20,
            300,
            200,
            color=image.COLOR_GREEN,
            thickness=3
        )


        disp.show(img)



if __name__ == "__main__":
    main()