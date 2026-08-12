# 脚本分类清单

## 上游标准入口

`train.py`、`val.py`、`detect.py`、`export.py`、`benchmarks.py` 和 `hubconf.py` 保持根目录位置，以免破坏 YOLOv5 上游用法。

## 当前论文与部署入口

- `examples/dust/inference/flask_yolo.py`、`examples/dust/inference/flask_yolo_postprocess.py`：与当前 `refine` 集成的检测/服务实验。
- `examples/dust/inference/yolov5_det.py`：个人检测封装。
- `examples/dust/web/`：Web、摄像头和队列示例。
- `examples/dust/visualization/yolov5_hitmap.py`：热力图可视化。
- `examples/dust/utilities/`：数据拆分、统计转换和流测试工具。
- `calcu_v/`：运动或速度相关实验。

## 历史快照

`archive/legacy/` 保存日期、`ori`、`test` 后缀及旧接口实验。`archive/legacy/refine-root/` 使用早期 `TSYDD.update()` 接口，不是当前 `refine.NDS.refine_box()` 实现。归档文件用于追溯，不作为复现入口。

`calcu_v/refine_box.py` 因与 `refine/refine_box.py` 完全相同且没有调用者而删除，可从 Git 历史恢复。
