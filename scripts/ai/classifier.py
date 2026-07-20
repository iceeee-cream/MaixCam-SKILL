"""
MaixCAM Image Classification Demo

功能:
    AI分类示例

说明:
    模型路径需要根据实际部署修改
"""


from maix import nn



def main():

    model = nn.NN(
        "/root/model.mud"
    )


    result = model.classify(
        "/root/test.jpg"
    )


    print(
        result
    )


if __name__ == "__main__":
    main()