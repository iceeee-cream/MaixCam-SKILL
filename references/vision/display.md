
# MaixCAM Display 显示模块

# 1. 模块介绍

`maix.display` 是 MaixCAM / MaixCAM-Pro 的显示模块。

主要功能：

- 显示图像
- 显示视觉处理结果
- MaixVision实时预览
- LCD输出

适用：

```
MaixCAM

MaixCAM-Pro

MaixPy
```

---

# 2. 导入模块

```python
from maix import display
```

通常配合：

```python
from maix import camera
```

完整流程：

```
camera

↓

image处理

↓

display显示
```

---

# 3. Display对象

## 3.1 创建显示对象

函数：

```python
display.Display()
```

示例：

```python
disp = display.Display()
```

创建后：

可以使用：

```python
disp.show()
```

显示图像。

---

# 4. 显示图像

## show()

功能：

将Image对象显示到屏幕。

函数：

```python
disp.show(img)
```

参数：

| 参数 | 说明            |
| ---- | --------------- |
| img  | image.Image对象 |

示例：

```python
img = cam.read()

disp.show(img)
```

---

# 5. 摄像头显示完整示例

```python
from maix import camera
from maix import display


cam = camera.Camera(
    320,
    240
)


disp = display.Display()


while True:

    img = cam.read()


    disp.show(img)
```

运行效果：

```
摄像头采集

↓

实时显示到屏幕
```

---

# 6. 与视觉算法结合

显示模块通常位于视觉流程最后。

例如：

颜色识别：

```
camera

↓

image.find_blobs()

↓

draw_rect()

↓

display.show()
```

矩形检测：

```
camera

↓

find_rects()

↓

draw_rect()

↓

display.show()
```

---

# 7. 绘制结果显示

示例：

```python
from maix import image


img.draw_rect(
    100,
    100,
    200,
    150
)


disp.show(img)
```

显示内容：

- 检测框
- 目标位置
- 识别结果
- 调试信息

---

# 8. 对应示例代码

本模块对应：

```
scripts/camera/
```

包含：

| 文件              | 功能           |
| ----------------- | -------------- |
| camera_display.py | 摄像头实时显示 |

视觉显示相关：

```
scripts/draw/
```

包含：

| 文件           | 功能     |
| -------------- | -------- |
| draw_line.py   | 显示线   |
| draw_rect.py   | 显示矩形 |
| draw_circle.py | 显示圆   |

---

# 9. 常见问题

## 9.1 黑屏

可能原因：

- 摄像头未初始化
- 图像为空
- 分辨率不匹配

检查：

```python
img = cam.read()

print(img)
```

---

## 9.2 显示延迟

原因：

- 分辨率过高
- 图像处理过慢

优化：

降低：

- width
- height
- 算法复杂度

视觉算法显示建议：

- 颜色识别、二维码、AprilTag、矩形、圆形、直线、边缘等算法默认让摄像头输出 `320x240`。
- `disp.show(img)` 显示同一张已经处理过的低分辨率图。
- 不要为了显示再创建高分辨率图，否则可能触发快速帧缓冲不足。

## 9.3 Out of fast Frame Buffer Stack Memory

如果运行日志出现：

```text
MemoryError: Out of fast Frame Buffer Stack Memory
Trigger signal, code:SIGSEGV(11)
```

优先降低 `camera.Camera(width, height)` 的宽高。视觉算法默认使用 `320x240`，需要更清晰时再尝试 `640x480`。

---

# 10. AI调用规则

用户需求：

- 显示摄像头画面
- 显示检测结果
- 显示识别框

AI流程：

```
references/vision/display.md

↓

references/vision/camera.md

↓

scripts/camera/camera_display.py

↓

修改代码
```

生成代码必须：

使用：

```python
from maix import display
```

禁止：

使用：

```python
cv2.imshow()
```

禁止：

使用：

```python
matplotlib
```

---

# 11. 模块关系

```
camera

↓

image

↓

display
```

说明：

camera：

负责输入。

image：

负责处理。

display：

负责输出。

---

# 12. 文档对应关系

```
display.md

↓

scripts/camera/camera_display.py

↓

scripts/draw/*
```
