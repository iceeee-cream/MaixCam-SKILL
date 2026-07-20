
# MaixCAM Time 时间模块

# 1. 模块介绍

`maix.time` 是 MaixCAM / MaixPy 中用于时间管理的系统模块。

主要功能：

- 获取系统时间
- 程序延时
- 计算运行时间
- FPS统计
- 性能测试

适用：

```
MaixCAM

MaixCAM-Pro

MaixPy
```

---

# 2. 应用场景

## 延时控制

例如：

控制执行周期：

```
读取摄像头

↓

处理图像

↓

等待

↓

下一次循环
```

---

## FPS计算

视觉程序常用于：

- 计算帧率
- 优化算法速度
- 测试运行性能

流程：

```
记录开始时间

↓

执行算法

↓

记录结束时间

↓

计算耗时
```

---

# 3. 导入模块

```python
from maix import time
```

---

# 4. 延时函数

## sleep_ms()

功能：

毫秒级延时。

示例：

```python
time.sleep_ms(
    100
)
```

表示：

```
等待100ms
```

---

## sleep()

功能：

秒级延时。

示例：

```python
time.sleep(
    1
)
```

表示：

```
等待1秒
```

---

# 5. 获取时间

## time_ms()

功能：

获取当前时间。

返回：

```
毫秒(ms)
```

示例：

```python
start = time.time_ms()
```

应用：

计算程序耗时。

---

# 6. 性能测试

示例：

```python
from maix import time



start = time.time_ms()



# 图像处理代码

result = img.find_rects()



end = time.time_ms()



print(
    "cost:",
    end-start,
    "ms"
)
```

输出：

```
cost: 20 ms
```

---

# 7. FPS计算

视觉程序：

```python
start = time.time_ms()



img = cam.read()


# 图像处理



end = time.time_ms()



fps = 1000 / (end-start)
```

用于：

- 摄像头优化
- 算法优化
- 性能比较

---

# 8. 与视觉模块结合

典型视觉循环：

```
camera

↓

time记录

↓

image处理

↓

display显示

↓

计算FPS
```

示例：

```python
from maix import camera
from maix import display
from maix import time



cam = camera.Camera(
    320,
    240
)


disp = display.Display()



while True:


    start = time.time_ms()



    img = cam.read()


    disp.show(img)



    cost = (
        time.time_ms()
        -
        start
    )


    print(
        "cost:",
        cost
    )
```

---

# 9. 对应示例代码

当前示例：

```
scripts/
```

时间模块通常被其他模块调用：

- camera
- detect
- ai

例如：

```
scripts/camera/

scripts/detect/

scripts/ai/
```

---

# 10. 常见问题

## 程序运行过快

原因：

循环没有延时。

解决：

加入：

```python
time.sleep_ms()
```

---

## FPS计算错误

检查：

- 时间单位
- 是否使用毫秒
- 是否包含完整处理流程

---

# 11. AI调用规则

用户需求：

- 延时
- 定时任务
- FPS显示
- 性能测试

AI流程：

```
time.md

↓

对应功能脚本

↓

添加时间统计
```

生成代码必须：

使用：

```python
from maix import time
```

禁止：

使用：

```python
import datetime
```

禁止：

使用：

```python
time.sleep()
```

替代 MaixPy 时间接口。

---

# 12. 模块关系

系统性能分析：

```
camera

↓

image

↓

time

↓

display
```

AI模型优化：

```
image

↓

nn

↓

time统计推理速度
```

时间模块主要用于视觉程序调试和性能优化。
