
# MaixCAM Tracking 目标跟踪模块

# 1. 模块介绍

目标跟踪（Tracking）是在目标已经检测到之后，持续获取目标位置并更新目标状态的过程。

目标跟踪通常不会单独使用，而是配合：

- maix.camera
- maix.image
- AI检测模型

共同完成完整视觉流程。

适用平台：

```
MaixCAM

MaixCAM-Pro

MaixPy
```

---

# 2. 基本流程

典型流程：

```
Camera

↓

获取图像

↓

目标检测

↓

初始化Tracker

↓

持续更新目标位置

↓

绘制结果

↓

Display显示
```

---

# 3. 常见应用

目标跟踪适用于：

- 小车跟随
- 人体跟踪
- 颜色目标跟踪
- AprilTag跟踪
- AI目标跟踪
- 云台控制
- 机器人视觉

---

# 4. 跟踪方式

## 4.1 颜色跟踪

先识别颜色：

```python
img.find_blobs()
```

获得目标中心：

```python
blob.cx()

blob.cy()
```

持续读取目标坐标。

对应示例：

```
scripts/color/color_detect.py
```

---

## 4.2 几何目标跟踪

可以跟踪：

- 矩形
- 圆形
- 直线

例如：

```python
rects = img.find_rects()
```

更新矩形位置。

对应：

```
scripts/detect/rectangle_detect.py
```

---

## 4.3 AI目标跟踪

AI模型识别：

```
YOLO

↓

获取目标框

↓

记录目标ID

↓

更新目标位置
```

对应：

```
scripts/ai/yolo_detect.py
```

---

# 5. 绘制跟踪结果

通常会绘制：

- 矩形框
- 中心点
- ID编号
- 跟踪轨迹

例如：

```python
img.draw_rect(
    rect
)

img.draw_circle(
    cx,
    cy,
    5
)

img.draw_string(
    cx,
    cy,
    "Target"
)
```

---

# 6. 跟踪信息

常用信息：

| 信息     | 说明       |
| -------- | ---------- |
| 中心坐标 | cx、cy     |
| 宽高     | w、h       |
| 面积     | pixels     |
| 目标ID   | AI模型提供 |
| 方向     | 可用于控制 |

---

# 7. 控制流程

机器人控制流程：

```
Camera

↓

Image

↓

Detection

↓

Tracking

↓

UART

↓

STM32

↓

舵机

↓

目标跟随
```

---

# 8. 对应示例代码

颜色跟踪：

```
scripts/color/color_detect.py
```

矩形跟踪：

```
scripts/detect/rectangle_detect.py
```

圆形跟踪：

```
scripts/detect/circle_detect.py
```

AI目标：

```
scripts/ai/yolo_detect.py
```

---

# 9. 常见问题

## 目标丢失

原因：

- 光照变化
- 遮挡
- 阈值设置错误

建议：

- 调整颜色阈值
- 提高检测频率
- 使用AI检测

---

## 跟踪抖动

原因：

- 摄像头噪声
- 图像分辨率过低
- 目标过小

建议：

- 提高分辨率
- 增加目标面积过滤
- 使用滤波算法

---

# 10. AI调用规则

用户需求：

- 跟踪目标
- 跟随物体
- 云台跟踪
- 机器人跟踪

AI流程：

```
tracking.md

↓

camera.md

↓

image.md

↓

scripts/

↓

修改对应示例
```

生成代码必须：

- 使用 MaixPy API
- 优先复用已有示例
- 保留初始化流程

禁止：

- 使用 OpenCV Tracker
- 使用 OpenMV Tracker
- 使用其他平台视觉库

---

# 11. 文档对应关系

```
tracking.md

↓

scripts/color/

↓

scripts/detect/

↓

scripts/ai/
```

目标跟踪本身依赖于目标检测，因此应优先参考对应的检测示例，再在其基础上实现持续跟踪逻辑。
