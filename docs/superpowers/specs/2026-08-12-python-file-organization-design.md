# YOLOv5 Python 文件平衡整理设计

日期：2026-08-12

## 目标

减少仓库根目录中的个人实验脚本和重复实现，使论文复现入口、部署示例、工具脚本和历史快照边界清晰，同时保持 YOLOv5 上游标准入口及现有算法行为。

## 根目录边界

根目录保留 YOLOv5 上游标准入口：`train.py`、`val.py`、`detect.py`、`export.py`、`benchmarks.py`、`hubconf.py`。论文跟踪核心统一使用 `refine/` 包，不再把根目录的 `Tracker.py`、`track.py`、`TSYDD.py` 和 `iou_giou_matching.py` 当作当前实现。

## 目标结构

```text
examples/dust/
├── inference/       # 当前推理与 API 集成示例
├── web/             # Flask、摄像头和 Web 服务示例
├── visualization/   # 热力图、视频裁剪与格式转换
└── utilities/       # 数据拆分与统计转换工具

archive/legacy/
├── inference/       # ori、日期或被替代的推理快照
├── web/             # 日期、test 或被替代的服务快照
└── refine-root/     # 根目录旧版跟踪实现
```

移动后的可用示例应通过仓库根目录运行，并在需要时把仓库根目录加入 Python 模块搜索路径。当前主入口和归档快照必须由 `docs/script-inventory.md` 明确标识。

## 文件决策规则

- 上游标准入口保持原位。
- 当前论文或部署入口移动到 `examples/dust/` 的职责目录。
- 文件名带 `ori`、日期、`test`，或已有更明确主版本的快照，移动到 `archive/legacy/`。
- `calcu_v/refine_box.py` 与 `refine/refine_box.py` 完全相同，删除前先确认没有独立导入者；删除由 Git 历史提供恢复能力。
- 其他非完全重复文件不删除。用途不确定时归档并记录，不猜测合并。
- `calcu_v/` 保留为独立实验目录，其包内导入统一指向当前 `refine` 或改为相对导入，具体取决于实际接口差异。

## 导入与兼容性

移动前建立静态导入/调用清单。每次移动同时更新所有已确认调用者、README 命令和脚本清单。根目录旧 `refine` 文件的调用者迁移到 `refine.*`；如果旧接口与当前核心接口不兼容，则调用者与对应旧实现一起归档，而不是强行改变算法。

不改变论文阈值、跟踪状态机或检测结果语义。历史脚本只要求语法可解析，不承诺在缺少旧权重、视频流或服务配置时可执行。

## 验证与发布

- 当前 `refine` 聚焦测试全部通过。
- 当前示例通过语法编译和静态导入路径检查。
- 归档脚本通过语法编译；外部资产依赖记录在清单中。
- 根目录除上游入口和必要打包文件外不再散落个人 Python 脚本。
- Git 提交中不出现权重、数据集、训练输出或缓存。
- 变更以独立提交推送至 `Risesharply/dust-detection-yolov5`。

