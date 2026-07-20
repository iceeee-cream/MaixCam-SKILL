# MaixCAM / MaixCAM-Pro MaixPy Skill

## Skill 定位

本 Skill 用于生成、修改和检查运行在 MaixCAM / MaixCAM-Pro 上的 MaixPy 代码。

所有输出必须只根据本库提供的资料：

1. `references/` 中记录的 MaixPy 官方 API 用法。
2. `scripts/` 中已经给出的示例代码。
3. 用户本次对话中额外提供的官方示例代码。

禁止为了补全功能而混入 OpenCV、OpenMV、CanMV、Arduino、树莓派或桌面 Python 的写法。

## 固定工作流程

处理任何 MaixCAM 代码需求时，必须按以下顺序工作：

1. 根据用户需求定位关键词，例如“摄像头”“拍照”“红色识别”“YOLO”“串口发送”。
2. 查询 `AI_INDEX.md`，找到对应的 reference 和 script。
3. 阅读对应 `references/` 文档，确认 API、参数、限制和常见问题。
4. 阅读最接近的 `scripts/` 示例。
5. 只在示例代码基础上做最小必要修改。
6. 输出完整、可直接运行的单文件 MaixPy 代码，或修改对应示例文件。

如果 `references/` 和 `scripts/` 都没有覆盖某个 API，必须明确说明“当前库未提供该 API 示例”，不要自行编造代码。

## API 调用优先级

1. `references/` 中记录的 MaixPy API。
2. `scripts/` 中已经验证过的调用方式。
3. 用户在本次对话中贴出的官方示例代码。

常用 MaixPy 导入形式只限本库示例已经使用的风格，例如：

```python
from maix import camera, display, image, app, time
from maix import gpio, pwm, uart
from maix import nn
```

## 示例代码修改规则

- 保留示例的整体结构：必要 import、初始化、主循环、显示或输出逻辑。
- 只修改与需求相关的局部内容，例如阈值、模型路径、串口号、引脚号、绘制颜色、检测参数。
- 视觉算法示例必须显式设置较低摄像头分辨率。颜色识别、二维码、AprilTag、矩形、圆形、直线、边缘等 `image` 算法默认使用 `320x240`；确实需要更大画面时最高优先使用 `640x480`，并在代码顶部写成可修改变量。
- 不要让视觉算法直接处理传感器默认/原始大图，例如 `2560x1440`、`1920x1080`、`1280x720`。这类尺寸容易触发 `MemoryError: Out of fast Frame Buffer Stack Memory`，严重时会跟随 `SIGSEGV(11)`。
- 显示画面必须显示同一张低分辨率处理图，避免为了显示再额外创建大图或多份帧缓冲。
- 不添加本库没有出现过的第三方依赖。
- 不把桌面 Python、PC 摄像头、OpenCV 或 OpenMV 代码改写进 MaixCAM 示例。
- 不使用 `try/except` 包裹所有逻辑来掩盖 API 问题，除非原示例或 reference 明确需要。
- 不确定的模型路径、串口号、引脚号必须写成文件顶部可修改变量。

## 禁止使用的 API 和依赖

以下内容不能作为 MaixCAM 代码输出：

- OpenCV：`cv2`
- OpenMV：`sensor` 以及 OpenMV 专属 API
- K230 CanMV 专属 API
- Arduino C/C++ API
- Raspberry Pi：`RPi.GPIO`、`picamera`、`gpiozero`
- 桌面硬件库或通用替代库：`machine`、`numpy`

## 输出约束

- Python 示例文件头部必须说明功能、使用模块、对应文档、适用硬件。
- 优先输出可直接复制到 MaixPy IDE 或板端运行的单文件脚本。
- 说明依赖的模型文件、外设接线或可修改参数。
- 生成摄像头视觉代码时，必须在文件顶部提供 `CAMERA_WIDTH`、`CAMERA_HEIGHT` 这类可修改变量，并默认设为 `320`、`240`。
- 如果用户贴出 `Out of fast Frame Buffer Stack Memory`、`SIGSEGV(11)` 或传感器启动日志后崩溃，优先修改分辨率和算法输入尺寸，不要把问题判断为阈值错误。
- `Import "maix" could not be resolved` 是 PC 编辑器/Pyright 缺少板端 MaixPy 模块的提示，不代表板端运行失败；不要为了消除该提示改成其他平台库。
- 如果用户要求修改库文件，优先修改 `scripts/` 中最接近的示例，不创建无关新文件。
