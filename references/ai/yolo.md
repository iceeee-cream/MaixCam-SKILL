
# MaixCAM YOLO目标检测模块

# 1. 模块介绍

YOLO 是一种实时目标检测算法。

MaixCAM 可以通过部署 YOLO 模型实现：

- 目标检测
- 分类定位
- 实时视觉识别

适用：

```
MaixCAM

MaixCAM-Pro
```

---

# 2. YOLO检测流程

完整流程：

```
Camera

↓

Image

↓

YOLO模型

↓

目标框

↓

绘制结果

↓

输出控制
```

---

# 3. 检测结果

YOLO输出：

| 数据  | 说明   |
| ----- | ------ |
| class | 类别   |
| score | 置信度 |
| x     | 目标X  |
| y     | 目标Y  |
| w     | 宽     |
| h     | 高     |

---

# 4. 基本使用

导入：

```python
from maix import nn
```

加载模型：

```python
model = nn.NN(
    "/root/yolo.mud"
)
```

---

# 5. 检测流程

示例流程：

```python
img = cam.read()


result = model.detect(
    img
)
```

然后：

```
解析结果

↓

draw_rect()

↓

display.show()
```

---

# 6. 结果可视化

检测框：

```python
img.draw_rect(
    x,
    y,
    w,
    h
)
```

显示类别：

```python
img.draw_string(
    x,
    y,
    label
)
```

---

# 7. 对应示例代码

路径：

```
scripts/ai/yolo_detect.py
```

---

# 8. 应用场景

适用于：

- 目标识别
- 智能车
- 机器人视觉
- 工业检测

---

# 9. 常见问题

## 推理速度慢

原因：

- 输入分辨率过高
- 模型过大
- 图像处理耗时

优化：

- 降低输入尺寸
- 使用轻量模型

---

## 检测不到目标

检查：

- 模型类别
- 标签文件
- 输入格式
- 模型路径

---

# 10. AI调用规则

用户需求：

- YOLO检测
- 目标识别
- 物体检测

AI流程：

```
yolo.md

↓

model.md

↓

scripts/ai/yolo_detect.py

↓

修改类别和模型
```

生成代码必须：

- 使用MaixPy AI接口
- 参考已有YOLO示例

禁止：

- 使用ultralytics
- 使用PyTorch YOLO
- 使用OpenCV DNN
