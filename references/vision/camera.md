

# MaixCAM Camera 模块

# 1. 模块介绍

maix.camera 是 MaixPy 中用于控制摄像头的模块。

支持：

- MaixCAM
- MaixCAM-Pro

主要功能：

- 初始化摄像头
- 获取实时图像
- 图像采集
- 配合 image 模块进行视觉处理

---

# 2. 导入模块

```python
from maix import camera
```



3. Camera对象
   3.1 创建摄像头

函数：

camera.Camera()

作用：

创建摄像头对象。

示例：

cam = camera.Camera(
    640,
    480
)
参数说明
参数	说明
width	图像宽度
height	图像高度
format	图像格式
fps	帧率
4. 常用函数
4.1 read()

功能：

获取当前摄像头图像。

使用：

img = cam.read()

返回：

image.Image
4.2 close()

功能：

关闭摄像头资源。

示例：

cam.close()
5. 基础使用流程
初始化Camera

↓

循环读取图像

↓

图像处理

↓

显示或者输出结果
6. 完整示例
摄像头显示
from maix import camera
from maix import display

cam = camera.Camera(
    640,
    480
)

disp = display.Display()

while True:

    img = cam.read()

    disp.show(img)

7. 对应示例代码

本模块对应：

scripts/camera/

包含：

文件	功能
camera_basic.py	摄像头读取
camera_display.py	摄像头显示
camera_snapshot.py	图片保存
8. 常见问题
摄像头无法打开

检查：

摄像头连接
固件版本
MaixPy版本
图像黑屏

检查：

摄像头初始化参数
显示初始化
9. AI调用规则

当用户需求：

打开摄像头
获取图像
实时显示

AI必须：

第一步：

查询：

references/vision/camera.md

第二步：

查找：

scripts/camera/

第三步：

基于已有代码修改。

禁止：

import cv2

禁止：

import sensor

---

这样一个 md 就包含全部。

你的 `image.md`：

应该包含：

maix.image

├── Image对象
├── draw_line()
├── draw_rect()
├── draw_circle()
├── draw_string()
├── find_blobs()
├── find_rects()
├── find_circles()
├── find_lines()
├── find_edges()

↓

scripts/draw
scripts/color
scripts/detect

---

你的 `detection.md` 可以取消。

因为：

检测本质属于 image API。

---

你的 `color.md` 也可以取消。

因为：

颜色识别就是：

image.find_blobs()

放在：

image.md

里面。

---

最终：

vision/

camera.md
摄像头全部内容

image.md
图像处理+检测+绘制全部内容

display.md
显示全部内容

这样 AI 查找路径：

用户需求

↓

对应模块md

↓

找到API

↓

找到scripts

↓

生成代码
