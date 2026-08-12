# 本地实验资产

以下资产仅保留在本机，不提交 GitHub：

- `weights/`、`*.pt`：YOLOv5 检查点。
- `data/dust/`：扬尘数据集。
- `runs/`、视频和图像：训练或推理输出。
- `configs/*.local.yaml`：包含真实摄像头地址的本地配置。

推荐把检测权重放在 `weights/best.pt`。如需公开权重或数据集，应使用单独的
Release 或数据存储服务，并同时提供校验值和许可证。
