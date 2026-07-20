# MaixCAM-SKILL

这是一个面向 **Sipeed MaixCAM / MaixCAM-Pro** 的 MaixPy 知识库与示例代码集合。

目标是让 AI 只根据本库中经过整理的官方 API 说明和示例代码，生成适用于 MaixCAM 平台的视觉、AI 和硬件控制程序。

## 使用原则

- 先查 `AI_INDEX.md`。
- 再读对应的 `references/` API 文档。
- 最后基于 `scripts/` 中最接近的示例做最小修改。
- 不引入本库未提供的第三方库或其他开发板 API。

## 仓库结构

```text
MaixCAM-SKILL/
├── SKILL.md                 # AI 行为规则入口
├── README.md                # 项目说明
├── AI_INDEX.md              # 需求到文档/示例的检索索引
├── examples.md              # 示例调用原则
├── FAQ.md                   # 常见限制说明
├── references/              # MaixPy API 参考
│   ├── environment.md
│   ├── ai/
│   │   ├── model.md
│   │   ├── tensor.md
│   │   └── yolo.md
│   ├── hardware/
│   │   ├── gpio.md
│   │   ├── pwm.md
│   │   └── uart.md
│   ├── system/
│   │   └── time.md
│   └── vision/
│       ├── camera.md
│       ├── display.md
│       ├── image.md
│       └── tracking.md
└── scripts/                 # 可运行示例代码
    ├── ai/
    ├── camera/
    ├── color/
    ├── detect/
    ├── draw/
    └── hardware/
```

`scripts/hadware/` 是历史拼写错误目录，仅为兼容保留；新文档和新示例统一指向 `scripts/hardware/`。
