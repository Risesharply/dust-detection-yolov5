# 相对原版 YOLOv5 的改动

本仓库以 YOLOv5 7.0 为检测基线，项目自定义代码集中在以下位置：

- `methods/refine_tracking/`：论文第四章的 GIoU 关联与时序筛选后处理。
- `scripts/run_tracking.py`：YOLOv5 + refine 的标准视频复现入口。
- `apps/flask_multicam/`：多摄像头采集、共享模型推理和 MJPEG 服务。
- `scripts/run_flask_multicam.py`：Flask 服务启动文件。
- `configs/cameras.example.yaml`：不含真实账号的配置示例。

后处理插入在 YOLOv5 模型推理和 NMS 之后、检测框缩放与绘制之前：

```text
输入帧 -> YOLOv5 -> NMS -> RefinePostprocessor.refine_box()
       -> scale_boxes -> 绘制/保存
```

传入 refine 的张量每行为 `[x1, y1, x2, y2, confidence, class_id]`。
`--class-id` 指定需要进行时序筛选的类别，默认值为 `0`。算法默认参数保持
原研究实现，不对 YOLOv5 上游模型核心进行侵入式修改。

旧代码中无条件 `.cuda()`、写死权重路径、固定四路 RTSP、多个客户端抢占
同一结果队列以及未释放视频资源的问题已经修复。
