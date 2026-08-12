"""Start the configurable YOLOv5 multi-camera Flask service."""

import argparse


def parse_args():
    parser = argparse.ArgumentParser(description="YOLOv5 Flask multi-camera service")
    parser.add_argument("--config", required=True, help="camera service YAML")
    return parser.parse_args()


def main():
    args = parse_args()
    import logging
    import threading
    from apps.flask_multicam import create_app
    from apps.flask_multicam.config import load_config
    from apps.flask_multicam.processors import YoloV5TrackingProcessor
    from apps.flask_multicam.service import InferenceService
    from models.common import DetectMultiBackend
    from utils.torch_utils import select_device

    config = load_config(args.config)
    if not config["weights"]:
        raise ValueError("config must define weights")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    device = select_device(config["device"])
    model = DetectMultiBackend(config["weights"], device=device)
    service = InferenceService(config["streams"], lambda _name: YoloV5TrackingProcessor(model, device), threading.Event())
    service.start()
    try:
        create_app(service).run(host=config["host"], port=config["port"], threaded=True, use_reloader=False)
    finally:
        service.stop()


if __name__ == "__main__":
    main()
