"""YOLOv5 frame processor used by the multi-camera service."""

import torch

from methods.refine_tracking import RefinePostprocessor


class YoloV5TrackingProcessor:
    def __init__(self, model, device, image_size=640, confidence=0.45, iou=0.45, class_id=0):
        self.model, self.device = model, device
        self.image_size, self.confidence, self.iou, self.class_id = image_size, confidence, iou, class_id
        self.postprocessor = RefinePostprocessor()

    def __call__(self, frame):
        from utils.augmentations import letterbox
        from utils.general import non_max_suppression, scale_boxes
        from utils.plots import Annotator, colors

        image = letterbox(frame, self.image_size, stride=self.model.stride, auto=True)[0]
        image = torch.from_numpy(image.transpose((2, 0, 1))[::-1].copy()).to(self.device).float() / 255
        with torch.inference_mode():
            prediction = self.model(image.unsqueeze(0))
            detections = non_max_suppression(prediction, self.confidence, self.iou)[0]
        detections = self.postprocessor.refine_box(detections, self.class_id)
        annotator = Annotator(frame.copy(), line_width=2)
        if len(detections):
            detections[:, :4] = scale_boxes(image.shape[1:], detections[:, :4], frame.shape).round()
            for *xyxy, confidence, class_id in reversed(detections):
                label = f"{self.model.names[int(class_id)]} {float(confidence):.2f}"
                annotator.box_label(xyxy, label, color=colors(int(class_id), True))
        return annotator.result()
