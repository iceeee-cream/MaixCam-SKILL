"""
MaixCAM YOLO Detection Demo

功能:
    YOLO目标检测模板


使用:

maix.nn
"""


from maix import nn



def main():

    detector = nn.NN(
        "/root/yolo.mud"
    )


    result = detector.detect(
        "/root/image.jpg"
    )


    print(
        result
    )



if __name__ == "__main__":
    main()