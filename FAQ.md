# FAQ.md

## 可以使用 OpenCV 吗？
不可以。MaixCAM / MaixCAM-Pro 代码必须使用 MaixPy API，禁止 `cv2`。

## 可以使用 OpenMV 的 sensor API 吗？
不可以。摄像头使用 `from maix import camera`。

## 可以使用 machine 或 numpy 吗？
不可以。本 Skill 示例禁止 `machine` 和 `numpy`，硬件和图像处理使用 MaixPy 模块。

## 示例路径里为什么有 hadware？
这是历史拼写错误目录，保留以避免删除已有文件。新增和索引统一使用 `scripts/hardware/`。

## 模型文件路径怎么写？
使用变量，例如 `MODEL_PATH = "/root/models/yolo.mud"`，并提醒用户把模型放到板端对应路径。

## 代码运行在哪里？
运行在 MaixCAM / MaixCAM-Pro 的 MaixPy 环境，不是 PC Python。

## Pyright 提示 Import "maix" could not be resolved 怎么办？
这是 PC 编辑器无法找到板端 MaixPy 模块的提示。代码应上传到 MaixCAM / MaixCAM-Pro 的 MaixPy 环境运行，不要因此改成 `cv2`、`sensor`、`machine` 或其他平台库。

## 运行时报 Out of fast Frame Buffer Stack Memory 怎么办？
这是图像算法输入尺寸过大导致快速帧缓冲不足。颜色识别、二维码、AprilTag、矩形、圆形、直线、边缘等视觉算法默认使用 `320x240`，最多优先尝试 `640x480`。不要直接对 `2560x1440`、`1920x1080`、`1280x720` 等大图运行 `find_blobs()` 或其他检测算法。

如果日志后面还有 `SIGSEGV(11)`，仍然先按内存问题处理：降低 `camera.Camera(width, height)` 的宽高，显示同一张低分辨率图，不额外创建大图。
