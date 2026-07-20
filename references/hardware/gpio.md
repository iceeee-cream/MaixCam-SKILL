
# MaixCAM GPIO 通用输入输出模块

# 1. 模块介绍

GPIO（General Purpose Input Output）是 MaixCAM 的通用输入输出接口。

主要用途：

- 控制LED
- 读取按键
- 控制外部设备
- 读取传感器状态
- 输出控制信号

适用：

```
MaixCAM

MaixCAM-Pro

MaixPy
```

---

# 2. 应用场景

常见应用：

## 输出控制

例如：

```
MaixCAM

↓

GPIO输出

↓

LED / 继电器 / 模块控制
```

---

## 输入检测

例如：

```
按键

↓

GPIO输入

↓

MaixCAM读取状态
```

---

# 3. 导入模块

```python
from maix import gpio
```

---

# 4. GPIO对象

## GPIO初始化

创建GPIO对象：

```python
pin = gpio.GPIO(
    7,
    gpio.Mode.OUT
)
```

参数：

| 参数 | 说明     |
| ---- | -------- |
| pin  | GPIO编号 |
| mode | 工作模式 |

---

# 5. GPIO模式

## 输出模式

```python
gpio.Mode.OUT
```

用途：

- LED
- 控制信号
- 电平输出

---

## 输入模式

```python
gpio.Mode.IN
```

用途：

- 按键
- 开关
- 传感器输出

---

# 6. 输出控制

## value()

功能：

设置GPIO电平。

示例：

```python
pin.value(
    1
)
```

输出：

```
HIGH
```

设置低电平：

```python
pin.value(
    0
)
```

输出：

```
LOW
```

---

# 7. 输入读取

读取GPIO状态：

```python
state = pin.value()
```

返回：

```
0

或者

1
```

示例：

```python
if pin.value():

    print(
        "button pressed"
    )
```

---

# 8. 完整示例

## GPIO输出

```python
from maix import gpio


def main():


    led = gpio.GPIO(
        7,
        gpio.Mode.OUT
    )


    while True:


        led.value(
            1
        )



if __name__ == "__main__":

    main()
```

---

## GPIO输入

```python
from maix import gpio


def main():


    key = gpio.GPIO(
        7,
        gpio.Mode.IN
    )


    while True:


        value = key.value()


        print(
            value
        )



if __name__ == "__main__":

    main()
```

---

# 9. 与视觉结合

GPIO可以用于视觉系统控制。

例如：

识别目标后：

```
camera

↓

image

↓

目标检测

↓

GPIO输出

↓

LED亮起
```

示例：

```python
if target_found:

    gpio.value(
        1
    )
```

---

# 10. 对应示例代码

本模块对应：

```
scripts/hardware/gpio/
```

包含：

| 文件           | 功能     |
| -------------- | -------- |
| gpio_output.py | GPIO输出 |
| gpio_input.py  | GPIO输入 |

---

# 11. 常见问题

## GPIO没有反应

检查：

- GPIO编号是否正确
- 模式是否正确
- 电平是否匹配

---

## 外部设备不工作

检查：

- 是否共地(GND)
- 电压是否匹配
- 是否需要驱动电路

---

# 12. AI调用规则

用户需求：

- 控制LED
- 读取按键
- 控制IO

AI流程：

```
gpio.md

↓

scripts/hardware/gpio/

↓

修改GPIO编号
```

生成代码必须：

使用：

```python
from maix import gpio
```

禁止：

使用：

```python
RPi.GPIO
```

禁止：

使用：

```python
machine.Pin
```

---

# 13. 模块关系

硬件控制流程：

```
视觉识别

↓

GPIO

↓

外部设备
```

GPIO通常用于简单实时控制。

复杂通信建议使用：

- UART
- I2C
- SPI

```

```
