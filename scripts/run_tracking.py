"""Run YOLOv5 inference followed by the refine temporal postprocessor."""

import argparse
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="YOLOv5 dust detection with refine post-processing")
    parser.add_argument("--weights", required=True, help="YOLOv5 checkpoint")
    parser.add_argument("--source", required=True, help="video file, camera index, or stream URL")
    parser.add_argument("--device", default="", help="CUDA index such as 0, or cpu")
    parser.add_argument("--output", default="runs/dust/tracking.mp4")
    parser.add_argument("--image-size", type=int, default=640)
    parser.add_argument("--confidence", type=float, default=0.45)
    parser.add_argument("--iou", type=float, default=0.45)
    parser.add_argument("--class-id", type=int, default=0, help="class refined over time")
    return parser.parse_args()


def main():
    args = parse_args()
    import cv2
    import torch
    from models.common import DetectMultiBackend
    from methods.refine_tracking import RefinePostprocessor
    from utils.augmentations import letterbox
    from utils.general import non_max_suppression, scale_boxes
    from utils.plots import Annotator, colors
    from utils.torch_utils import select_device

    device = select_device(args.device)
    model = DetectMultiBackend(args.weights, device=device)
    stride, names = model.stride, model.names
    source = int(args.source) if args.source.isdigit() else args.source
    capture = cv2.VideoCapture(source)
    if not capture.isOpened():
        raise RuntimeError(f"cannot open source: {args.source}")
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    fps = capture.get(cv2.CAP_PROP_FPS) or 25.0
    width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    writer = cv2.VideoWriter(str(output), cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))
    postprocessor = RefinePostprocessor()
    try:
        while True:
            ok, frame = capture.read()
            if not ok:
                break
            image = letterbox(frame, args.image_size, stride=stride, auto=True)[0]
            image = torch.from_numpy(image.transpose((2, 0, 1))[::-1].copy()).to(device).float() / 255
            prediction = model(image.unsqueeze(0))
            detections = non_max_suppression(prediction, args.confidence, args.iou)[0]
            detections = postprocessor.refine_box(detections, args.class_id)
            annotator = Annotator(frame, line_width=2)
            if len(detections):
                detections[:, :4] = scale_boxes(image.shape[1:], detections[:, :4], frame.shape).round()
                for *xyxy, confidence, class_id in reversed(detections):
                    label = f"{names[int(class_id)]} {float(confidence):.2f}"
                    annotator.box_label(xyxy, label, color=colors(int(class_id), True))
            writer.write(annotator.result())
    finally:
        capture.release()
        writer.release()


if __name__ == "__main__":
    main()
