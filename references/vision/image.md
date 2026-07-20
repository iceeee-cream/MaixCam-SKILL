
# MaixCAM Image 图像处理模块

# 1. 模块介绍

`maix.image` 是 MaixCAM / MaixCAM-Pro 中用于图像处理的核心模块。

主要功能：

- 图像对象管理
- 图像绘制
- 图像分析
- 颜色识别
- 几何检测
- 特征提取

适用平台：

```
MaixCAM

MaixCAM-Pro

MaixPy
```

---

# 2. 导入模块

使用：

```python
from maix import image
```

通常与摄像头一起使用：

```python
from maix import camera
from maix import display
```

典型流程：

```
camera

↓

获取Image对象

↓

image处理

↓

display显示
```

---

# 3. Image对象

摄像头读取后返回：

```python
img = cam.read()
```

img 类型：

```
image.Image
```

Image对象包含：

- 图像数据
- 图像尺寸
- 绘制接口
- 检测接口

---

# 4. 图像基本信息

## width()

获取图像宽度。

示例：

```python
width = img.width()
```

---

## height()

获取图像高度。

示例：

```python
height = img.height()
```

---

# 5. 图像绘制功能

## 5.1 draw_line()

功能：

绘制直线。

函数：

```python
img.draw_line(
    x1,
    y1,
    x2,
    y2
)
```

参数：

| 参数 | 说明  |
| ---- | ----- |
| x1   | 起点X |
| y1   | 起点Y |
| x2   | 终点X |
| y2   | 终点Y |

示例：

```python
img.draw_line(
    0,
    0,
    200,
    200
)
```

对应示例：

```
scripts/draw/draw_line.py
```

---

## 5.2 draw_rect()

功能：

绘制矩形。

函数：

```python
img.draw_rect(
    x,
    y,
    w,
    h
)
```

参数：

| 参数 | 说明    |
| ---- | ------- |
| x    | 左上角X |
| y    | 左上角Y |
| w    | 宽      |
| h    | 高      |

示例：

```python
img.draw_rect(
    100,
    100,
    200,
    150
)
```

对应：

```
scripts/draw/draw_rect.py
```

---

## 5.3 draw_circle()

功能：

绘制圆。

函数：

```python
img.draw_circle(
    x,
    y,
    r
)
```

参数：

| 参数 | 说明  |
| ---- | ----- |
| x    | 圆心X |
| y    | 圆心Y |
| r    | 半径  |

示例：

```python
img.draw_circle(
    320,
    240,
    50
)
```

对应：

```
scripts/draw/draw_circle.py
```

---

## 5.4 draw_string()

功能：

绘制文字。

示例：

```python
img.draw_string(
    10,
    10,
    "MaixCAM"
)
```

应用：

- 调试信息
- 显示识别结果
- FPS显示

---

# 6. 颜色识别

## find_blobs()

功能：

检测指定颜色区域。

常用于：

- 红色识别
- 蓝色识别
- 黄色识别
- 色块定位

函数：

```python
img.find_blobs(
    thresholds
)
```

---

## LAB阈值

格式：

```
(Lmin,Lmax,
 Amin,Amax,
 Bmin,Bmax)
```

示例：

```python
RED = (
    20,
    80,
    20,
    127,
    0,
    80
)
```

检测：

```python
blobs = img.find_blobs(
    [
        RED
    ]
)
```

返回：

```
Blob对象列表
```

Blob常用接口：

| 函数     | 作用     |
| -------- | -------- |
| rect()   | 获取区域 |
| cx()     | 中心X    |
| cy()     | 中心Y    |
| pixels() | 像素数量 |

示例：

```python
for blob in blobs:

    img.draw_rect(
        blob.rect()
    )
```

对应：

```
scripts/color/color_detect.py
```

---

# 7. 几何检测

# 7.1 find_rects()

功能：

检测矩形。

函数：

```python
img.find_rects()
```

返回：

```
Rect对象列表
```

Rect接口：

| 函数      | 作用     |
| --------- | -------- |
| rect()    | 矩形坐标 |
| corners() | 四个角点 |

示例：

```python
rects = img.find_rects()


for r in rects:

    img.draw_rect(
        r.rect()
    )
```

对应：

```
scripts/detect/rectangle_detect.py
```

---

# 7.2 find_circles()

功能：

圆检测。

函数：

```python
img.find_circles()
```

返回：

```
Circle对象
```

常用：

| 函数 | 作用  |
| ---- | ----- |
| x()  | 圆心X |
| y()  | 圆心Y |
| r()  | 半径  |

示例：

```python
circles = img.find_circles()


for c in circles:

    img.draw_circle(
        c.x(),
        c.y(),
        c.r()
    )
```

对应：

```
scripts/detect/circle_detect.py
```

---

# 7.3 find_lines()

功能：

直线检测。

函数：

```python
img.find_lines()
```

返回：

Line对象。

常用：

| 函数 | 作用  |
| ---- | ----- |
| x1() | 起点X |
| y1() | 起点Y |
| x2() | 终点X |
| y2() | 终点Y |

示例：

```python
lines = img.find_lines()


for line in lines:

    img.draw_line(
        line.x1(),
        line.y1(),
        line.x2(),
        line.y2()
    )
```

对应：

```
scripts/detect/line_detect.py
```

---

# 7.4 find_edges()

功能：

边缘检测。

示例：

```python
edge = img.find_edges()
```

应用：

- 轮廓分析
- 边缘提取

对应：

```
scripts/detect/edge_detect.py
```

---

# 8. 二维码识别

## find_qrcodes()

功能：

二维码检测。

示例：

```python
codes = img.find_qrcodes()


for code in codes:

    print(
        code.payload()
    )
```

对应：

```
scripts/detect/qrcode_detect.py
```

---

# 9. AprilTag识别

## find_apriltags()

功能：

AprilTag定位。

应用：

- 机器人定位
- 视觉导航

示例：

```python
tags = img.find_apriltags()
```

对应：

```
scripts/detect/apriltag_detect.py
```

---

# 10. 完整视觉处理流程

标准流程：

```
camera.Camera()

↓

camera.read()

↓

得到Image

↓

image处理

↓

draw结果

↓

display.show()
```

视觉算法内存要求：

- `find_blobs()`、`find_rects()`、`find_circles()`、`find_lines()`、`find_edges()`、`find_qrcodes()`、`find_apriltags()` 默认使用 `320x240` 输入。
- 如果需要更大画面，先尝试 `640x480`。
- 不要直接处理传感器原始大图，例如 `2560x1440`、`1920x1080`、`1280x720`。
- 出现 `MemoryError: Out of fast Frame Buffer Stack Memory` 或随后出现 `SIGSEGV(11)` 时，优先降低摄像头分辨率。

完整示例：

```python
from maix import camera
from maix import display


CAMERA_WIDTH = 320
CAMERA_HEIGHT = 240

cam = camera.Camera(
    CAMERA_WIDTH,
    CAMERA_HEIGHT
)


disp = display.Display()


while True:

    img = cam.read()


    rects = img.find_rects()


    for r in rects:

        img.draw_rect(
            r.rect()
        )


    disp.show(img)
```

---

# 11. 对应示例代码

| 功能     | 示例                               |
| -------- | ---------------------------------- |
| 绘制直线 | scripts/draw/draw_line.py          |
| 绘制矩形 | scripts/draw/draw_rect.py          |
| 绘制圆   | scripts/draw/draw_circle.py        |
| 颜色识别 | scripts/color/color_detect.py      |
| 矩形检测 | scripts/detect/rectangle_detect.py |
| 圆检测   | scripts/detect/circle_detect.py    |
| 直线检测 | scripts/detect/line_detect.py      |
| 边缘检测 | scripts/detect/edge_detect.py      |
| 二维码   | scripts/detect/qrcode_detect.py    |
| AprilTag | scripts/detect/apriltag_detect.py  |

---

# 12. 常见问题

## 为什么不能使用OpenCV？

因为：

MaixCAM 使用 MaixPy 原生图像接口。

禁止：

```python
import cv2
```

---

## 为什么不能使用OpenMV代码？

OpenMV：

```python
import sensor
```

不适用于 MaixCAM。

MaixCAM：

```python
from maix import camera
```

---

# 13. AI调用规则

当用户需求：

## 图像处理

查询：

```
references/vision/image.md
```

## 颜色识别

流程：

```
image.md

↓

scripts/color/

↓

修改阈值
```

## 目标检测

流程：

```
image.md

↓

scripts/detect/

↓

修改算法
```

生成代码时必须：

- 使用 MaixPy API
- 优先参考 scripts
- 保留示例结构

禁止：

- 自行创造API
- 使用OpenCV替代
- 使用其他平台代码

---

# 文档对应关系

```
image.md

↓

scripts/

├── color

├── detect

└── draw
```
