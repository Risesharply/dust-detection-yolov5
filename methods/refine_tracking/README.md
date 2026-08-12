# Refine 时序后处理

该方法接收 YOLOv5 NMS 后的检测张量，格式为
`[x1, y1, x2, y2, confidence, class_id]`。它使用跨帧 GIoU
关联维护目标轨迹，并根据轨迹状态筛除不稳定的扬尘检测框。

标准调用入口是 `scripts/run_tracking.py`。每个视频源必须拥有独立的
`RefinePostprocessor` 实例；不可在不同摄像头之间共享轨迹状态。

跟踪部分参考并改编自
[bochinski/iou-tracker](https://github.com/bochinski/iou-tracker)，原项目采用
MIT License，并对应 Bochinski 等人在 AVSS 2017/2018 发表的 IOU/V-IOU
Tracker 工作。具体版权说明见仓库 `NOTICE.md`。
