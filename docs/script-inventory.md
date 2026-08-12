# 脚本分类清单

## 上游标准入口

`train.py`、`val.py`、`detect.py`、`export.py`、`benchmarks.py` 和 `hubconf.py` 保持根目录位置，以免破坏 YOLOv5 上游用法。

## 论文与部署入口

- `detect_with_API.py`、`929_flask_yolo_postprocess.py`、`10_1_flask_yolo.py`：与 `refine` 集成的检测/服务实验。
- `demo_run_API.py`、`demo_run_tsydd.py`：算法演示。
- `yolov5_hitmap.py`：热力图可视化。
- `calcu_v/`：运动或速度相关实验。

## 本地工具与待确认文件

根目录其余带日期、编号、`test`、`ori` 后缀的脚本可能是实验快照。发布前先保留原位，不在缺少运行记录时合并或删除。后续可根据论文复现链路再迁移到 `examples/dust/`。

