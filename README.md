# 基于 YOLOv5 与时序后处理的扬尘检测

方法概述：类扬尘物导致视频扬尘检测中误检较多，本方法利用时序特征剔除误检。YOLOv5 检测结果在 NMS 后进入基于
GIoU 关联和轨迹状态的 refine 后处理，用于筛除跨帧不稳定的扬尘检测框。

## 运行入口

```powershell
python scripts/run_tracking.py --weights weights/best.pt --source video.mp4 --device 0
python scripts/run_flask_multicam.py --config configs/cameras.local.yaml
```

本仓库不发布数据集、训练权重、真实摄像头地址或推理输出。请参考
[复现说明](docs/REPRODUCTION.md)准备本地文件。

## 项目自定义代码

- `methods/refine_tracking/`：论文核心时序后处理源码。
- `scripts/run_tracking.py`：YOLOv5 加载、NMS、refine、绘制和视频保存。
- `apps/flask_multicam/`：多摄像头采集、共享模型推理和 MJPEG 服务。
- `configs/cameras.example.yaml`：脱敏配置示例。
- [YOLOv5 改动说明](docs/YOLOV5_CHANGES.md)：相对上游的改动位置和数据流。

训练、验证、基础检测与导出仍使用上游入口 `train.py`、`val.py`、
`detect.py` 和 `export.py`。

## 来源与许可

项目基于 [Ultralytics YOLOv5 7.0](https://github.com/ultralytics/yolov5)，
遵循仓库中的 GNU GPL v3 许可证。跟踪实现参考并改编自
[bochinski/iou-tracker](https://github.com/bochinski/iou-tracker)（MIT
License）。详细版权与论文引用见 [NOTICE.md](NOTICE.md)。
