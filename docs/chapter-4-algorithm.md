# 第四章算法与源码对应关系

YOLOv5 完成单帧检测与 NMS，`methods/refine_tracking/` 再对指定类别执行
跨帧 GIoU 关联和轨迹状态筛选。

| 论文功能 | 当前源码 |
| --- | --- |
| IoU/GIoU 与检测框匹配 | `methods/refine_tracking/matching.py` |
| 单条轨迹状态和生命周期 | `methods/refine_tracking/track.py` |
| 多目标轨迹集合更新 | `methods/refine_tracking/tracker.py` |
| 扬尘框时序筛选 | `methods/refine_tracking/postprocessor.py` |
| 运动状态辅助逻辑 | `methods/refine_tracking/motion.py` |
| 视频复现入口 | `scripts/run_tracking.py` |
| 多摄像头服务入口 | `scripts/run_flask_multicam.py` |

输入输出格式和完整调用顺序见 `docs/YOLOV5_CHANGES.md`。
