
# MaixCAM Tensor 数据模块

# 1. 模块介绍

Tensor 是 AI 模型运行时的数据结构。

主要用于：

- 保存输入数据
- 保存模型输出
- 数据转换
- AI推理过程传递

适用：

```
MaixCAM

MaixCAM-Pro

MaixPy
```

---

# 2. Tensor作用

AI流程：

```
Image

↓

Tensor

↓

Neural Network

↓

Result
```

---

# 3. 数据类型

常见：

- 图片数据
- 特征数据
- 模型输出

---

# 4. Tensor基本流程

示例：

```
摄像头

↓

Image对象

↓

转换Tensor

↓

输入模型

↓

获取结果
```

---

# 5. 与image关系

视觉AI通常：

```
camera

↓

image.Image

↓

tensor

↓

nn模型
```

---

# 6. 注意事项

## 输入尺寸

模型通常要求固定输入：

例如：

```
224×224

320×320

640×640
```

需要根据模型要求调整。

---

## 数据格式

注意：

- RGB/BGR
- uint8
- float32

不同模型要求不同。

---

# 7. 对应模块

相关：

```
maix.tensor

maix.nn
```

---

# 8. AI调用规则

涉及：

- 模型输入
- 数据转换
- 推理错误

查询：

```
tensor.md

↓

model.md

↓

scripts/ai/
```

禁止：

直接生成未知Tensor转换代码。
