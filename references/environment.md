
# MaixCAM 开发环境安装与连接指南

本文档用于指导 MaixCAM / MaixCAM-Pro 开发环境搭建。

适用平台：

- Sipeed MaixCAM
- Sipeed MaixCAM-Pro

开发环境：

- MaixVision
- MaixPy
- MaixCDK

本文介绍：

- MaixVision安装
- USB连接方式
- WiFi网络连接方式
- SSH远程开发
- 文件传输
- 常见问题排查

---

# 1. 开发环境组成

MaixCAM视觉开发主要包含：

| 组件        | 作用                   |
| ----------- | ---------------------- |
| MaixVision  | Python编辑、运行、调试 |
| MaixPy      | MaixCAM Python运行环境 |
| MaixCAM固件 | 板端系统               |
| USB Type-C  | 数据通信               |
| WiFi        | 网络调试               |
| TF卡        | 文件存储               |

整体开发流程：

```text
电脑

↓

MaixVision

↓

USB/WiFi

↓

MaixCAM

↓

运行视觉程序

↓

摄像头图像处理
```
