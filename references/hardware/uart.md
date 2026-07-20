
# MaixCAM UART 串口通信模块

# 1. 模块介绍

UART（Universal Asynchronous Receiver Transmitter）是 MaixCAM 常用的串行通信接口。

主要用途：

- 与 STM32 通信
- 与 Arduino 通信
- 发送视觉识别结果
- 接收外部控制指令
- 调试输出

适用：

```
MaixCAM

MaixCAM-Pro

MaixPy
```

---

# 2. 应用场景

典型视觉控制流程：

```
Camera

↓

Image Processing

↓

目标识别

↓

UART发送结果

↓

MCU控制
```

例如：

颜色识别：

```
检测红色物体

↓

发送:

RED,120,80

↓

STM32控制舵机
```

---

# 3. 导入模块

```python
from maix import uart
```

---

# 4. 创建UART对象

## UART初始化

示例：

```python
device = uart.UART(
    "/dev/ttyS0",
    115200
)
```

参数：

| 参数     | 说明     |
| -------- | -------- |
| device   | 串口设备 |
| baudrate | 波特率   |

常用波特率：

```
9600

115200

460800
```

---

# 5. 发送数据

## write()

功能：

发送字节数据。

示例：

```python
device.write(
    b"hello"
)
```

发送字符串：

```python
msg = "OK\r\n"


device.write(
    msg.encode()
)
```

---

# 6. 接收数据

## read()

功能：

读取UART数据。

示例：

```python
data = device.read()


print(data)
```

返回：

```
bytes
```

---

# 7. 完整示例

## UART发送

```python
from maix import uart
import time


def main():


    device = uart.UART(
        "/dev/ttyS0",
        115200
    )


    while True:


        device.write(
            b"maixcam\r\n"
        )


        time.sleep(1)



if __name__ == "__main__":

    main()
```

---

# 8. 与视觉结合

示例：

```
camera

↓

image.find_blobs()

↓

获取目标坐标

↓

UART发送
```

代码流程：

```python
for blob in blobs:


    x = blob.cx()

    y = blob.cy()


    msg = "{},{}".format(
        x,
        y
    )


    uart.write(
        msg.encode()
    )
```

---

# 9. 对应示例代码

本模块对应：

```
scripts/hardware/uart/
```

包含：

| 文件            | 功能     |
| --------------- | -------- |
| uart_send.py    | UART发送 |
| uart_receive.py | UART接收 |

---

# 10. 常见问题

## 无法接收数据

检查：

- TX/RX是否交叉连接
- GND是否连接
- 波特率是否一致

连接：

```
MaixCAM TX

↓

MCU RX



MaixCAM RX

↓

MCU TX
```

---

## 数据乱码

原因：

- 波特率不同
- 编码错误

检查：

```python
115200
8N1
```

---

# 11. AI调用规则

用户需求：

- 串口通信
- 发送识别结果
- 与MCU通信

AI流程：

```
uart.md

↓

scripts/hardware/uart/

↓

修改通信协议
```

生成代码必须：

使用：

```python
from maix import uart
```

禁止：

使用：

```python
pyserial
```

禁止：

使用：

```python
serial.Serial()
```

---

# 12. 模块关系

视觉控制系统：

```
camera

↓

image

↓

AI

↓

UART

↓

MCU

↓

执行机构
```

UART通常作为 MaixCAM 与外部控制系统的数据接口。
