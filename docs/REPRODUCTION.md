# YOLOv5 扬尘检测复现

## 环境和权重

安装仓库原有依赖，并另外确保 Flask 与 PyYAML 可用。检测权重和数据集不随
公开仓库发布，请将自己的权重放在 `weights/` 下。

## 命令行视频推理

```powershell
python scripts/run_tracking.py --weights weights/best.pt --source path/to/video.mp4 --device 0
```

CPU 推理使用 `--device cpu`。默认结果写到 `runs/dust/tracking.mp4`，可通过
`--output` 修改。

## Flask 多摄像头服务

复制 `configs/cameras.example.yaml` 为一个不会提交 Git 的本地配置，填写
权重和视频源，然后运行：

```powershell
python scripts/run_flask_multicam.py --config configs/cameras.local.yaml
```

浏览器访问 `http://127.0.0.1:5000/`。健康检查为 `/health`，视频源列表为
`/streams`，单路流地址为 `/video_feed/<stream_id>`。每路采集线程支持断线
重连，GPU 模型由单个推理线程共享，每路 refine 状态相互隔离。
