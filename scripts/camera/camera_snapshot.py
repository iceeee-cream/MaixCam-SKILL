"""
MaixCAM Snapshot Demo

功能:
    获取单张图片并保存

使用API:
    maix.camera
"""


from maix import camera


def main():

    cam = camera.Camera(
        640,
        480
    )


    img = cam.read()


    img.save(
        "/root/capture.jpg"
    )


    print(
        "save success"
    )


if __name__ == "__main__":
    main()