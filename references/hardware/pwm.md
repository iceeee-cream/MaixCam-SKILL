
# MaixCAM PWM 脉宽调制模块

# 1. 模块介绍

PWM（Pulse Width Modulation，脉宽调制）是一种通过控制高低电平时间比例实现模拟控制效果的技术。

MaixCAM 中 PWM 主要用于：

- 舵机控制
- 电机控制
- LED亮度调节
- 蜂鸣器控制
- 外部模块控制

适用：

```
MaixCAM

MaixCAM-Pro

MaixPy
```

---

# 2. PWM应用场景

## 舵机控制

典型流程：

```
MaixCAM

↓

PWM输出

↓

舵机转动
```

例如：

视觉检测目标位置：

```
camera

↓

目标识别

↓

计算偏差

↓

PWM控制舵机
```

---

## 电机控制

PWM可以控制：

- 电机速度
- 电机方向（配合驱动器）

---

## LED控制

通过改变占空比：

```
低占空比

↓

低亮度


高占空比

↓

高亮度
```

---

# 3. 导入模块

```python
from maix import pwm
```

---

# 4. PWM对象

## 创建PWM

示例：

```python
pwm_device = pwm.PWM(
    0,
    50
)
```

参数：

| 参数    | 说明    |
| ------- | ------- |
| channel | PWM通道 |
| freq    | 频率    |

---

# 5. PWM频率

频率表示：

单位：

```
Hz
```

常用：

| 应用 | 频率           |
| ---- | -------------- |
| 舵机 | 50Hz           |
| LED  | 高频PWM        |
| 电机 | 根据驱动器设置 |

例如舵机：

```python
50
```

表示：

```
20ms周期
```

---

# 6. 占空比控制

PWM输出通过占空比控制。

示例：

```python
pwm_device.duty(
    50
)
```

表示：

```
50%占空比
```

---

# 7. 舵机控制

## 舵机原理

普通舵机：

```
50Hz PWM

↓

脉宽控制角度
```

常见：

| 角度  | PWM    |
| ----- | ------ |
| 0°   | 约5%   |
| 90°  | 约7.5% |
| 180° | 约10%  |

---

# 8. 舵机示例

```python
from maix import pwm
import time



def main():


    servo = pwm.PWM(
        0,
        50
    )


    while True:


        servo.duty(
            7.5
        )


        time.sleep(1)



if __name__ == "__main__":

    main()
```

---

# 9. 与视觉结合

PWM常用于视觉控制系统。

例如：

目标跟踪云台：

```
camera

↓

image.find_blobs()

↓

计算目标中心

↓

PWM调整舵机

↓

目标保持中心
```

控制流程：

```
视觉

↓

坐标误差

↓

PWM

↓

舵机
```

---

# 10. 对应示例代码

本模块对应：

```
scripts/hardware/pwm/
```

包含：

| 文件     | 功能        |
| -------- | ----------- |
| servo.py | PWM控制舵机 |

---

# 11. 常见问题

## 舵机不转

检查：

- PWM频率是否正确
- 电源是否足够
- 信号线连接是否正确

舵机通常需要：

```
VCC

GND

PWM信号
```

---

## 舵机抖动

原因：

- PWM频率错误
- 占空比范围错误
- 电源不稳定

建议：

- 使用独立供电
- 限制PWM范围

---

# 12. AI调用规则

用户需求：

- 控制舵机
- 控制电机
- PWM输出

AI流程：

```
pwm.md

↓

scripts/hardware/pwm/

↓

修改PWM参数
```

生成代码必须：

使用：

```python
from maix import pwm
```

禁止：

使用：

```python
Arduino Servo
```

禁止：

使用：

```python
RPi.GPIO PWM
```

---

# 13. 模块关系

视觉控制系统：

```
camera

↓

image

↓

目标位置

↓

PWM

↓

舵机/电机
```

PWM适用于实时控制执行机构。

```

```
