---
title: "资深计算机视觉工程师"
description: "资深计算机视觉工程师 - 来自工程（核心）领域的 Claude Code 技能。"
---

# 资深计算机视觉工程师

**领域：** 工程（核心） | **技能：** `senior-computer-vision` | **来源：** [`engineering-team/senior-computer-vision/SKILL.md`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/senior-computer-vision/SKILL.md)

---


# 资深计算机视觉工程师

用于目标检测、图像分割和视觉 AI 系统部署的生产级计算机视觉工程技能。

## 目录

- [快速入门](#快速入门)
- [核心专业知识](#核心专业知识)
- [技术栈](#技术栈)
- [工作流 1：目标检测流水线](#工作流-1目标检测流水线)
- [工作流 2：模型优化与部署](#工作流-2模型优化与部署)
- [工作流 3：自定义数据集准备](#工作流-3自定义数据集准备)
- [架构选择指南](#架构选择指南)
- [参考文档](#参考文档)
- [常用命令](#常用命令)

## 快速入门

```bash
# 为 YOLO 或 Faster R-CNN 生成训练配置
python scripts/vision_model_trainer.py models/ --task detection --arch yolov8

# 分析模型以寻找优化机会（量化、剪枝）
python scripts/inference_optimizer.py model.pt --target onnx --benchmark

# 使用增强功能构建数据集流水线
python scripts/dataset_pipeline_builder.py images/ --format coco --augment
```

## 核心专业知识

此技能提供以下方面的指导：

- **目标检测**：YOLO 系列 (v5-v11)、Faster R-CNN、DETR、RT-DETR
- **实例分割**：Mask R-CNN、YOLACT、SOLOv2
- **语义分割**：DeepLabV3+、SegFormer、SAM (Segment Anything)
- **图像分类**：ResNet、EfficientNet、Vision Transformers (ViT, DeiT)
- **视频分析**：目标跟踪 (ByteTrack, SORT)、动作识别
- **3D 视觉**：深度估计、点云处理、NeRF
- **生产环境部署**：ONNX、TensorRT、OpenVINO、CoreML

## 技术栈

| 类别 | 技术 |
|----------|--------------|
| 框架 | PyTorch, torchvision, timm |
| 检测 | Ultralytics (YOLO), Detectron2, MMDetection |
| 分割 | segment-anything, mmsegmentation |
| 优化 | ONNX, TensorRT, OpenVINO, torch.compile |
| 图像处理 | OpenCV, Pillow, albumentations |
| 标注 | CVAT, Label Studio, Roboflow |
| 实验跟踪 | MLflow, Weights & Biases |
| 推理服务 | Triton Inference Server, TorchServe |

## 工作流 1：目标检测流水线

从头开始构建目标检测系统时，请使用此工作流。

### 第 1 步：定义检测需求

分析检测任务需求：

```
检测需求分析：
- 目标对象：[列出要检测的具体类别]
- 实时性要求：[是/否，目标 FPS]
- 精度优先级：[速度与精度的权衡]
- 部署目标：[云端 GPU、边缘设备、移动端]
- 数据集大小：[图像数量，每个类别的标注数量]
```

### 第 2 步：选择检测架构

根据需求选择架构：

| 需求 | 推荐架构 | 原因 |
|-------------|-------------------------|-----|
| 实时性 (>30 FPS) | YOLOv8/v11, RT-DETR | 单阶段，针对速度进行了优化 |
| 高精度 | Faster R-CNN, DINO | 双阶段，更好的定位能力 |
| 小目标 | YOLO + SAHI, Faster R-CNN + FPN | 多尺度检测 |
| 边缘部署 | YOLOv8n, MobileNetV3-SSD | 轻量化架构 |
| 基于 Transformer | DETR, DINO, RT-DETR | 端到端，无需 NMS |

### 第 3 步：准备数据集

将标注转换为所需格式：

```bash
# COCO 格式（推荐）
python scripts/dataset_pipeline_builder.py data/images/ \
    --annotations data/labels/ \
    --format coco \
    --split 0.8 0.1 0.1 \
    --output data/coco/

# 验证数据集
python -c "from pycocotools.coco import COCO; coco = COCO('data/coco/train.json'); print(f'Images: {len(coco.imgs)}, Categories: {len(coco.cats)}')"
```

### 第 4 步：配置训练

生成训练配置：

```bash
# 用于 Ultralytics YOLO
python scripts/vision_model_trainer.py data/coco/ \
    --task detection \
    --arch yolov8m \
    --epochs 100 \
    --batch 16 \
    --imgsz 640 \
    --output configs/

# 用于 Detectron2
python scripts/vision_model_trainer.py data/coco/ \
    --task detection \
    --arch faster_rcnn_R_50_FPN \
    --framework detectron2 \
    --output configs/
```

### 第 5 步：训练与验证

```bash
# Ultralytics 训练
yolo detect train data=data.yaml model=yolov8m.pt epochs=100 imgsz=640

# Detectron2 训练
python train_net.py --config-file configs/faster_rcnn.yaml --num-gpus 1

# 在测试集上进行验证
yolo detect val model=runs/detect/train/weights/best.pt data=data.yaml
```

### 第 6 步：评估结果

需要分析的关键指标：

| 指标 | 目标 | 描述 |
|--------|--------|-------------|
| mAP@50 | >0.7 | IoU 为 0.5 时的平均精度均值 |
| mAP@50:95 | >0.5 | COCO 主要指标 |
| Precision (精确率) | >0.8 | 低误报率 |
| Recall (召回率) | >0.8 | 低漏检率 |
| 推理时间 | <33ms | 对应 30 FPS 实时性 |

## 工作流 2：模型优化与部署

在准备将训练好的模型用于生产环境部署时，请使用此工作流。

### 第 1 步：基准测试模型性能

```bash
# 测量当前模型性能
python scripts/inference_optimizer.py model.pt \
    --benchmark \
    --input-size 640 640 \
    --batch-sizes 1 4 8 16 \
    --warmup 10 \
    --iterations 100
```

预期输出：

```
基准性能 (PyTorch FP32):
- Batch 1: 45.2ms (22.1 FPS)
- Batch 4: 89.4ms (44.7 FPS)
- Batch 8: 165.3ms (48.4 FPS)
- 显存占用: 2.1 GB
- 参数量: 25.9M
```

### 第 2 步：选择优化策略

| 部署目标 | 优化路径 |
|-------------------|-------------------|
| NVIDIA GPU (云端) | PyTorch → ONNX → TensorRT FP16 |
| NVIDIA GPU (边缘) | PyTorch → TensorRT INT8 |
| Intel CPU | PyTorch → ONNX → OpenVINO |
| Apple Silicon | PyTorch → CoreML |
| 通用 CPU | PyTorch → ONNX Runtime |
| 移动端 | PyTorch → TFLite 或 ONNX Mobile |

### 第 3 步：导出为 ONNX

```bash
# 导出具有动态 Batch Size 的模型
python scripts/inference_optimizer.py model.pt \
    --export onnx \
    --input-size 640 640 \
    --dynamic-batch \
    --simplify \
    --output model.onnx

# 验证 ONNX 模型
python -c "import onnx; model = onnx.load('model.onnx'); onnx.checker.check_model(model); print('ONNX model valid')"
```

### 第 4 步：应用量化（可选）

使用校准数据集进行 INT8 量化：

```bash
# 生成校准数据集
python scripts/inference_optimizer.py model.onnx \
    --quantize int8 \
    --calibration-data data/calibration/ \
    --calibration-samples 500 \
    --output model_int8.onnx
```

量化影响分析：

| 精度 | 大小 | 速度 | 精度损失 |
|-----------|------|-------|---------------|
| FP32 | 100% | 1x | 0% |
| FP16 | 50% | 1.5-2x | <0.5% |
| INT8 | 25% | 2-4x | 1-3% |

### 第 5 步：转换为目标运行时

```bash
# TensorRT (NVIDIA GPU)
trtexec --onnx=model.onnx --saveEngine=model.engine --fp16

# OpenVINO (Intel)
mo --input_model model.onnx --output_dir openvino/

# CoreML (Apple)
python -c "import coremltools as ct; model = ct.convert('model.onnx'); model.save('model.mlpackage')"
```

### 第 6 步：基准测试优化后的模型

```bash
python scripts/inference_optimizer.py model.engine \
    --benchmark \
    --runtime tensorrt \
    --compare model.pt
```

预期加速效果：

```
优化结果：
- 原始模型 (PyTorch FP32): 45.2ms
- 优化后模型 (TensorRT FP16): 12.8ms
- 加速比: 3.5x
- 精度变化: -0.3% mAP
```

## 工作流 3：自定义数据集准备

在准备计算机视觉数据集进行训练时，请使用此工作流。

### 第 1 步：审计原始数据

```bash
# 分析图像数据集
python scripts/dataset_pipeline_builder.py data/raw/ \
    --analyze \
    --output analysis/
```

分析报告包括：

```
数据集分析：
- 图像总数：5,234
- 图像尺寸：640x480 到 4096x3072（可变）
- 格式：JPEG (4,891), PNG (343)
- 损坏文件：12 个
- 重复文件：45 对

标注分析：
- 检测到的格式：Pascal VOC XML
- 标注总数：28,456
- 类别：5 (car, person, bicycle, dog, cat)
- 分布：car (12,340), person (8,234), bicycle (3,456), dog (2,890), cat (1,536)
- 无标注图像：234
```

### 第 2 步：清理与验证

```bash
# 移除损坏和重复的图像
python scripts/dataset_pipeline_builder.py data/raw/ \
    --clean \
    --remove-corrupted \
    --remove-duplicates \
    --output data/cleaned/
```

### 第 3 步：转换标注格式

```bash
# 将 VOC 转换为 COCO 格式
python scripts/dataset_pipeline_builder.py data/cleaned/ \
    --annotations data/annotations/ \
    --input-format voc \
    --output-format coco \
    --output data/coco/
```

支持的格式转换：

| 源格式 | 目标格式 |
|------|-----|
| Pascal VOC XML | COCO JSON |
| YOLO TXT | COCO JSON |
| COCO JSON | YOLO TXT |
| LabelMe JSON | COCO JSON |
| CVAT XML | COCO JSON |

### 第 4 步：应用数据增强

```bash
# 生成增强配置
python scripts/dataset_pipeline_builder.py data/coco/ \
    --augment \
    --aug-config configs/augmentation.yaml \
    --output data/augmented/
```

推荐的检测任务增强方法：

```yaml
# configs/augmentation.yaml
augmentations:
  geometric:
    - horizontal_flip: { p: 0.5 }
    - vertical_flip: { p: 0.1 }  # 仅当具有旋转不变性时
    - rotate: { limit: 15, p: 0.3 }
    - scale: { scale_limit: 0.2, p: 0.5 }

  color:
    - brightness_contrast: { brightness_limit: 0.2, contrast_limit: 0.2, p: 0.5 }
    - hue_saturation: { hue_shift_limit: 20, sat_shift_limit: 30, p: 0.3 }
    - blur: { blur_limit: 3, p: 0.1 }

  advanced:
    - mosaic: { p: 0.5 }  # YOLO 风格的马赛克增强
    - mixup: { p: 0.1 }   # 图像混合
    - cutout: { num_holes: 8, max_h_size: 32, max_w_size: 32, p: 0.3 }
```

### 第 5 步：创建 训练/验证/测试 集划分

```bash
python scripts/dataset_pipeline_builder.py data/augmented/ \
    --split 0.8 0.1 0.1 \
    --stratify \
    --seed 42 \
    --output data/final/
```

划分策略指南：

| 数据集大小 | 训练集 | 验证集 | 测试集 |
|--------------|-------|-----|------|
| <1,000 张图像 | 70% | 15% | 15% |
| 1,000-10,000 | 80% | 10% | 10% |
| >10,000 | 90% | 5% | 5% |

### 第 6 步：生成数据集配置

```bash
# 用于 Ultralytics YOLO
python scripts/dataset_pipeline_builder.py data/final/ \
    --generate-config yolo \
    --output data.yaml

# 用于 Detectron2
python scripts/dataset_pipeline_builder.py data/final/ \
    --generate-config detectron2 \
    --output detectron2_config.py
```

## 架构选择指南

### 目标检测架构

| 架构 | 速度 | 精度 | 最佳用途 |
|--------------|-------|----------|----------|
| YOLOv8n | 1.2ms | 37.3 mAP | 边缘端、移动端、实时任务 |
| YOLOv8s | 2.1ms | 44.9 mAP | 速度与精度的平衡 |
| YOLOv8m | 4.2ms | 50.2 mAP | 通用用途 |
| YOLOv8l | 6.8ms | 52.9 mAP | 高精度 |
| YOLOv8x | 10.1ms | 53.9 mAP | 极致精度 |
| RT-DETR-L | 5.3ms | 53.0 mAP | Transformer，无需 NMS |
| Faster R-CNN R50 | 46ms | 40.2 mAP | 双阶段，高质量 |
| DINO-4scale | 85ms | 49.0 mAP | SOTA Transformer |

### 分割架构

| 架构 | 类型 | 速度 | 最佳用途 |
|--------------|------|-------|----------|
| YOLOv8-seg | 实例分割 | 4.5ms | 实时实例分割 |
| Mask R-CNN | 实例分割 | 67ms | 高质量掩膜 |
| SAM | 可提示分割 | 50ms | 零样本分割 |
| DeepLabV3+ | 语义分割 | 25ms | 场景解析 |
| SegFormer | 语义分割 | 15ms | 高效语义分割 |

### CNN 与 Vision Transformer 的权衡

| 特性 | CNN (YOLO, R-CNN) | ViT (DETR, DINO) |
|--------|-------------------|------------------|
| 所需训练数据 | 1K-10K 图像 | 10K-100K+ 图像 |
| 训练时间 | 快 | 慢（需要更多 Epoch） |
| 推理速度 | 较快 | 较慢 |
| 小目标检测 | 结合 FPN 表现良好 | 需要多尺度支持 |
| 全局上下文 | 有限 | 优秀 |
| 位置编码 | 隐式 | 显式 |

## 参考文档
→ 详见 `references/reference-docs-and-commands.md`

## 性能目标

| 指标 | 实时 | 高精度 | 边缘端 |
|--------|-----------|---------------|------|
| FPS | >30 | >10 | >15 |
| mAP@50 | >0.6 | >0.8 | >0.5 |
| 延迟 P99 | <50ms | <150ms | <100ms |
| GPU 显存 | <4GB | <8GB | <2GB |
| 模型大小 | <50MB | <200MB | <20MB |

## 资源

- **架构指南**：`references/computer_vision_architectures.md`
- **优化指南**：`references/object_detection_optimization.md`
- **部署指南**：`references/production_vision_systems.md`
- **脚本**：`scripts/` 目录下的自动化工具
