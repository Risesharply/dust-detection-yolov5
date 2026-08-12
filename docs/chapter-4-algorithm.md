# 第四章算法与代码对应关系

论文第四章研究基于多目标跟踪的堆场扬尘检测。整体流程由扬尘检测、帧间关联和预警判定组成。

## 检测网络

- `models/yolov5s-ghost-atten1.yaml`、`models/yolov5s-ghost-atten3.yaml`：Ghost 与 CBAM 消融/对照配置。
- `models/common.py`：`GhostConv`、`GhostBottleneck`、`C3Ghost` 与 `CBAM` 实现。
- `models/yolo.py`：模型解析器对上述模块的支持。
- `train.py`、`val.py`、`detect.py`：上游标准训练、验证和推理入口。

Ghost 模块减少卷积计算量；CBAM 在通道和空间维度增强关键扬尘特征。论文将改进网络记为 DSNet。

## 时序与跟踪核心

| 论文职责 | 代码 |
| --- | --- |
| 检测框 IoU/GIoU 计算与匹配 | `refine/iou_giou_matching.py` |
| 单条轨迹状态和生命周期 | `refine/track.py` |
| 多目标轨迹集合更新 | `refine/Tracker.py` |
| 扬尘框时序筛选 | `refine/TSYDD.py` |
| 设备/装载状态运动判断 | `refine/PPMove.py` |
| YOLOv5 检测框集成辅助 | `refine/refine_box.py` |

当前个人推理、Web 和可视化入口按职责整理在 `examples/dust/`；早期接口和日期快照保存在 `archive/legacy/`，不作为当前复现入口。

`refine` 接收每帧检测框，通过 GIoU 关联跨帧目标，维护 tentative、confirmed、deleted 状态，再按照轨迹连续性筛除不稳定检测。该实现参考并改编自 `bochinski/iou-tracker`，详细版权见 `NOTICE.md`。

## 对照实验边界

本仓库保存 YOLOv5 适配版。YOLOv8 对照仓库使用相同的跟踪思想，但保留其输入接口和实验参数；两个 `refine` 目录不能互相覆盖。
