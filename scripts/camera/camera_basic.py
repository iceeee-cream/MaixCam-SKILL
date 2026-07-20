"""
MaixCAM Camera Basic Demo

功能:
    摄像头初始化并获取图像

使用API:
    maix.camera

对应文档:
    references/vision/camera.md
"""


from maix import camera


def main():

    cam = camera.Camera(
        640,
        480
    )


    while True:

        img = cam.read()

        print(
            "image:",
            img.width(),
            img.height()
        )


if __name__ == "__main__":
    main()