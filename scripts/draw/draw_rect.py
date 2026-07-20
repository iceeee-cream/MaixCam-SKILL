"""
绘制矩形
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


        img.draw_rect(
            100,
            100,
            200,
            150,
            color=image.COLOR_RED,
            thickness=3
        )


        disp.show(img)



if __name__ == "__main__":
    main()