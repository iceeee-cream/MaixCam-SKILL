# examples.md

## 示例调用原则

- 先读 `AI_INDEX.md`，找到用户需求对应的 reference 和 script。
- 再读 reference 中的 API、参数、常见问题和调用限制。
- 最后基于 script 做小范围修改，输出完整 MaixPy 代码。
- 只使用本库 reference、script 和用户提供的官方示例代码。
- 如果本库没有对应示例，说明缺失点，不自行混入其他平台代码。
- 颜色识别、二维码、AprilTag、矩形、圆形、直线、边缘等视觉算法示例默认使用 `320x240`，避免快速帧缓冲不足。

## 示例目录

- `scripts/camera/`：摄像头初始化、预览、拍照。
- `scripts/color/`：颜色和色块识别。
- `scripts/detect/`：二维码、AprilTag、直线、圆、矩形、边缘检测。
- `scripts/draw/`：图像绘制。
- `scripts/ai/`：YOLO 目标检测和分类模型。
- `scripts/hardware/`：GPIO、PWM、UART。

## 历史目录

`scripts/hadware/` 是历史拼写错误目录，保留不删除。新文档统一指向 `scripts/hardware/`。
