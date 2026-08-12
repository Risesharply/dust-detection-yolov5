# YOLOv5 扬尘检测公开复现与多摄像头服务设计

## 目标

在不改变论文第四章 refine 后处理算法语义和默认参数的前提下，将仓库整理为适合公开复现的 YOLOv5 对照实验项目。公开入口同时覆盖命令行视频推理和 Flask 多摄像头演示，删除个人测试、重复实现、缓存、输出结果及本地环境信息。

## 范围

- 保留 YOLOv5 上游训练、验证、检测和导出能力。
- 将现有 `refine` 算法整理为职责清晰、可测试的 `methods/refine_tracking` 包。
- 提供 `scripts/run_tracking.py` 作为论文复现的标准入口。
- 提供 `scripts/run_flask_multicam.py` 作为 Flask 多摄像头扩展入口。
- 清楚记录相对原始 YOLOv5 的代码改动、检测框到 refine 的数据流和运行命令。
- 不提交权重、数据集、推理输出、真实 RTSP 地址、账号或密码。

## 目录与接口

```text
methods/refine_tracking/
  __init__.py
  tracker.py
  matching.py
  filtering.py
  README.md
apps/flask_multicam/
  __init__.py
  app.py
  capture.py
  service.py
  templates/index.html
configs/cameras.example.yaml
scripts/run_tracking.py
scripts/run_flask_multicam.py
docs/YOLOV5_CHANGES.md
docs/REPRODUCTION.md
tests/dust/
```

`methods.refine_tracking` 只公开后处理器及其必要的数据接口。文件名使用 `snake_case`，类名使用准确英文名称；旧的 `NDS` 名称可通过兼容别名暂时保留，但新入口使用语义化名称。

## 命令行数据流

1. 入口解析权重、视频源、设备、阈值和输出路径。
2. YOLOv5 推理适配器完成图像预处理、模型推理和 NMS。
3. 每帧的检测张量以 `[x1, y1, x2, y2, confidence, class_id]` 传给该视频源独占的 refine 实例。
4. refine 返回稳定后的检测结果；入口负责缩放、绘制和可选视频写出。
5. 摄像头、视频文件和目录读取失败时返回清楚的错误信息，并始终释放资源。

标准调用形式：

```powershell
python scripts/run_tracking.py --weights weights/best.pt --source video.mp4 --device 0
```

CPU 模式必须可被显式选择，不得无条件调用 `.cuda()`。

## Flask 多摄像头架构

- 配置文件声明任意数量的数据源；示例只使用占位 RTSP 地址。
- 每路数据源由一个采集工作线程维护，保存最新帧并在断线后有限退避重连。
- 单个推理工作线程串行访问一个 GPU 模型，避免多个线程同时操作模型。
- 每路数据源拥有独立 refine 状态，轨迹绝不跨摄像头共享。
- 每路结果使用线程安全的“最新帧”缓冲区；慢客户端不会阻塞采集或推理，也不会与其他客户端竞争消费队列。
- Flask 应用提供 `/`、`/streams`、`/video_feed/<stream_id>` 和 `/health`。
- 应用通过工厂函数创建，导入模块不得自动打开摄像头、加载模型或启动线程。
- 退出时设置停止事件，释放 `VideoCapture`，并有界等待工作线程结束。

标准调用形式：

```powershell
python scripts/run_flask_multicam.py --config configs/cameras.example.yaml
```

## 清理规则

- 删除重复的 Flask 实现、废弃注释块、乱码注释、个人测试脚本和 `archive/legacy`。
- 删除可再生成的缓存、日志、临时图像、视频和推理输出。
- 仅在确认没有正式入口或测试引用后删除 Python 文件。
- 对上游 YOLOv5 文件的必要修改必须记录在 `docs/YOLOV5_CHANGES.md`。

## 错误处理与日志

使用标准 `logging`，日志包含数据源标识而不暴露认证信息。配置错误在启动阶段失败；单路摄像头故障不终止其他视频源。空检测、空帧、JPEG 编码失败和客户端断开均作为正常边界条件处理。

## 测试与验收

- refine 的现有行为测试继续通过，并增加包公开接口测试。
- 使用伪模型验证每路 refine 状态隔离、最新帧覆盖和多客户端读取。
- 使用模拟 `VideoCapture` 验证断线重连和资源释放。
- CLI `--help` 与 Flask 配置解析不需要模型权重即可运行。
- Python 编译检查通过；仓库中不存在用户盘符绝对路径、真实 RTSP 凭据和被跟踪的缓存。
- README 能让新用户仅凭公开文件找到改动说明、权重放置位置、两个入口和完整命令。

## Git 与发布

重构按“算法包、CLI、Flask、文档与清理”分为可审阅提交。完成测试后推送到公开仓库 `Risesharply/dust-detection-yolov5`，不改写已有公开历史。
