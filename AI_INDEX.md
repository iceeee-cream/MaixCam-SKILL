# AI 检索索引

使用本库生成或修改 MaixCAM 代码时，先根据用户需求在本索引中定位对应的 reference 和 script。

## 摄像头

用户需求：打开摄像头、读取画面、实时预览。

- 查询：`references/vision/camera.md`、`references/vision/display.md`
- 示例：`scripts/camera/camera_basic.py`、`scripts/camera/camera_display.py`

用户需求：拍照、保存图片、截图。

- 查询：`references/vision/camera.md`、`references/vision/image.md`
- 示例：`scripts/camera/camera_snapshot.py`

## 图像与颜色

用户需求：识别红色、识别颜色、色块检测、找色块。

- 查询：`references/vision/image.md`
- 示例：`scripts/color/color_detect.py`
- 注意：默认使用 `320x240`，不要对传感器原始大图运行 `find_blobs()`。

用户需求：画框、画线、画圆、图像标注。

- 查询：`references/vision/image.md`、`references/vision/display.md`
- 示例：`scripts/draw/draw_rect.py`、`scripts/draw/draw_line.py`、`scripts/draw/draw_circle.py`

## 视觉检测

用户需求：二维码识别。

- 查询：`references/vision/image.md`
- 示例：`scripts/detect/qrcode_detect.py`
- 注意：默认使用 `320x240`，避免快速帧缓冲不足。

用户需求：AprilTag 识别。

- 查询：`references/vision/tracking.md`、`references/vision/image.md`
- 示例：`scripts/detect/apriltag_detect.py`
- 注意：默认使用 `320x240`，避免快速帧缓冲不足。

用户需求：直线、圆形、矩形、边缘检测。

- 查询：`references/vision/image.md`、`references/vision/tracking.md`
- 示例：`scripts/detect/line_detect.py`、`scripts/detect/circle_detect.py`、`scripts/detect/rectangle_detect.py`、`scripts/detect/edge_detect.py`
- 注意：默认使用 `320x240`，避免快速帧缓冲不足。

## AI

用户需求：YOLO 检测、目标检测、识别人、识别物体。

- 查询：`references/ai/yolo.md`、`references/ai/model.md`
- 示例：`scripts/ai/yolo_detect.py`

用户需求：图像分类、分类模型。

- 查询：`references/ai/model.md`、`references/ai/tensor.md`
- 示例：`scripts/ai/classifier.py`

## 硬件

用户需求：GPIO 输入、按键检测。

- 查询：`references/hardware/gpio.md`
- 示例：`scripts/hardware/gpio_input.py`

用户需求：GPIO 输出、点灯、控制 IO。

- 查询：`references/hardware/gpio.md`
- 示例：`scripts/hardware/gpio_output.py`

用户需求：PWM、舵机、占空比。

- 查询：`references/hardware/pwm.md`
- 示例：`scripts/hardware/servo.py`

用户需求：串口发送、串口接收、UART 通信。

- 查询：`references/hardware/uart.md`
- 示例：`scripts/hardware/uart_send.py`、`scripts/hardware/uart_receive.py`

## 系统与环境

用户需求：延时、FPS、计时。

- 查询：`references/system/time.md`
- 示例：所有摄像头、视觉和 AI 主循环示例

用户需求：环境配置、运行方式、硬件平台。

- 查询：`references/environment.md`
- 示例：全部 `scripts/`
