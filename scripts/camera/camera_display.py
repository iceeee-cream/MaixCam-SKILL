"""
MaixCAM Camera Display Demo

功能:
    摄像头实时显示

使用API:
    maix.camera
    maix.display
"""


from maix import camera
from maix import display



def main():

    cam = camera.Camera(
        640,
        480
    )

    disp = display.Display()


    while True:

        img = cam.read()

        disp.show(img)



if __name__ == "__main__":
    main()