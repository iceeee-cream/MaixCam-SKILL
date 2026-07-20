"""
颜色识别

功能:
    使用LAB阈值检测颜色区域

API:
    image.find_blobs()

注意:
    颜色识别会占用快速帧缓冲，默认使用 320x240。
    不要直接使用传感器原始大分辨率，否则可能触发
    Out of fast Frame Buffer Stack Memory。
"""


from maix import camera
from maix import display
from maix import image


CAMERA_WIDTH = 320
CAMERA_HEIGHT = 240


RED_THRESHOLD = (
    20,
    80,
    20,
    127,
    0,
    80
)



def main():

    cam = camera.Camera(
        CAMERA_WIDTH,
        CAMERA_HEIGHT
    )

    disp = display.Display()


    while True:

        img = cam.read()


        blobs = img.find_blobs(
            [
                RED_THRESHOLD
            ]
        )


        for blob in blobs:

            img.draw_rect(
                blob.rect(),
                color=image.COLOR_RED
            )


            img.draw_circle(
                blob.cx(),
                blob.cy(),
                5,
                color=image.COLOR_GREEN
            )


        disp.show(img)



if __name__ == "__main__":
    main()
