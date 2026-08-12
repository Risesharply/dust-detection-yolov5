# YOLOv5 Public Reproduction and Flask Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a clean public YOLOv5 dust-detection repository with a documented refine pipeline, a reproducible CLI, and a robust multi-camera Flask service.

**Architecture:** Keep the upstream YOLOv5 runtime intact. Place project-specific post-processing behind `methods.refine_tracking`, reuse one detector from application services, and keep independent post-process state per video source. Entry scripts perform dependency loading only after argument parsing.

**Tech Stack:** Python, PyTorch, OpenCV, Flask, PyYAML, pytest, YOLOv5 7.0.

## Global Constraints

- Preserve refine algorithm semantics and default parameters.
- Support both CPU and CUDA; never call `.cuda()` unconditionally.
- Do not commit weights, datasets, generated media, real RTSP URLs, credentials, or personal absolute paths.
- Keep upstream YOLOv5 commands working.
- Use standard logging and release all video resources during shutdown.

---

### Task 1: Refine package and compatibility

**Files:**
- Create: `methods/__init__.py`
- Create: `methods/refine_tracking/__init__.py`
- Move/modify: `refine/TSYDD.py` -> `methods/refine_tracking/postprocessor.py`
- Move/modify: remaining `refine/*.py` -> focused snake-case modules in `methods/refine_tracking/`
- Modify: `tests/test_refine.py`
- Create: `tests/dust/test_refine_public_api.py`

**Interfaces:**
- Produces: `RefinePostprocessor.refine_box(detections, class_id)` and temporary alias `NDS`.
- Preserves: `[x1, y1, x2, y2, confidence, class_id]` tensor input/output.

- [ ] Add a failing test importing `RefinePostprocessor` and `NDS` from `methods.refine_tracking` and comparing old/new outputs for representative empty, single-box, and multi-frame sequences.
- [ ] Run `pytest tests/test_refine.py tests/dust/test_refine_public_api.py -q`; verify the new import fails.
- [ ] Move modules with `git mv`, replace internal imports with package-qualified imports, define `__all__ = ["RefinePostprocessor", "NDS"]`, and retain `NDS = RefinePostprocessor` compatibility.
- [ ] Run the two test files and direct-call tests if the repository pytest environment cannot collect; verify output parity.
- [ ] Commit as `refactor: expose refine tracking package`.

### Task 2: YOLOv5 detector adapter and tracking CLI

**Files:**
- Create: `methods/yolov5_detector.py`
- Create: `scripts/run_tracking.py`
- Create: `tests/dust/test_yolov5_detector.py`
- Create: `tests/dust/test_tracking_cli.py`
- Replace/remove: `examples/dust/inference/yolov5_det.py`

**Interfaces:**
- Produces: `YoloV5Detector(weights, image_size=640, device="", confidence=0.45, iou=0.45)`.
- Produces: `detect(frames: list[np.ndarray]) -> tuple[list[Tensor], list[str]]`.
- CLI accepts `--weights`, `--source`, `--device`, `--output`, `--image-size`, `--confidence`, and `--iou`.

- [ ] Add tests with patched model loading that assert CPU tensors remain on CPU, device selection is honored, invalid empty sources fail clearly, and `--help` exits zero without loading torch weights.
- [ ] Run the tests and verify failures against the hard-coded adapter.
- [ ] Implement the adapter using `select_device`, `.to(device)`, inference mode, existing YOLOv5 loaders/NMS, and no global state.
- [ ] Implement the video CLI: open source, create one `RefinePostprocessor`, infer, refine, draw, optionally write output, and release capture/writer in `finally`.
- [ ] Run tests and `python scripts/run_tracking.py --help`.
- [ ] Commit as `feat: add reproducible YOLOv5 refine CLI`.

### Task 3: Multi-camera concurrency core

**Files:**
- Create: `apps/__init__.py`
- Create: `apps/flask_multicam/__init__.py`
- Create: `apps/flask_multicam/buffer.py`
- Create: `apps/flask_multicam/capture.py`
- Create: `apps/flask_multicam/service.py`
- Create: `tests/dust/test_multicam_service.py`

**Interfaces:**
- Produces: `LatestFrameBuffer.publish(frame)` and `wait_for_frame(after_version, timeout)`.
- Produces: `CaptureWorker(stream_id, source, input_buffer, stop_event, capture_factory=cv2.VideoCapture)`.
- Produces: `InferenceService(detector, stream_configs, stop_event)` with one inference loop and one postprocessor per stream.

- [ ] Test that latest-frame publication overwrites stale frames, multiple readers receive the same version, capture reconnects after failures, and postprocessor objects are distinct per stream.
- [ ] Run the test and verify missing modules fail.
- [ ] Implement condition-variable buffers, bounded reconnect backoff, source-aware logging, and deterministic `stop()/join()` behavior.
- [ ] Implement one shared detector call path and independent output buffers/postprocessors.
- [ ] Run the service tests, including shutdown assertions.
- [ ] Commit as `feat: add multi-camera inference service`.

### Task 4: Flask application and configuration

**Files:**
- Create: `apps/flask_multicam/app.py`
- Create: `apps/flask_multicam/config.py`
- Create: `apps/flask_multicam/templates/index.html`
- Create: `configs/cameras.example.yaml`
- Create: `scripts/run_flask_multicam.py`
- Create: `tests/dust/test_flask_multicam.py`

**Interfaces:**
- Produces: `load_config(path) -> ServiceConfig` and `create_app(service) -> Flask`.
- Routes: `/`, `/streams`, `/video_feed/<stream_id>`, `/health`.

- [ ] Add tests for invalid/missing configuration fields, dynamic stream lists, unknown stream 404, health JSON, multipart JPEG output, and import-without-side-effects.
- [ ] Run tests and verify failures.
- [ ] Implement dataclass-backed YAML validation; accept redacted `source` values and never log URL credentials.
- [ ] Implement Flask app factory and MJPEG generator reading versioned latest frames without consuming them.
- [ ] Add example YAML with two placeholder streams and CLI host/port overrides.
- [ ] Run tests and `python scripts/run_flask_multicam.py --help`.
- [ ] Commit as `feat: add configurable Flask multi-camera app`.

### Task 5: Public cleanup and documentation

**Files:**
- Create: `methods/refine_tracking/README.md`
- Create: `docs/YOLOV5_CHANGES.md`
- Create: `docs/REPRODUCTION.md`
- Modify: `README.md`, `.gitignore`, dependency file as needed
- Delete: superseded `refine/`, `archive/legacy/`, `calcu_v/`, duplicate/personal `examples/dust/` scripts and generated/cache files after reference scan

**Interfaces:**
- Documents both exact commands and the detector→NMS→refine→render flow.

- [ ] Run `rg` over every deletion candidate and retain any file referenced by a formal entry or test until its replacement exists.
- [ ] Remove only confirmed superseded files with `apply_patch`; extend `.gitignore` for weights, outputs, IDE files, caches, and local camera configs.
- [ ] Document original YOLOv5 modifications, data shapes, defaults, weight placeholders, CLI usage, Flask usage, configuration, and troubleshooting.
- [ ] Add third-party attribution for iou-tracker-derived work with its repository URL and applicable license notice.
- [ ] Scan tracked files for drive-letter paths, credentials, mojibake comments, `.pyc`, generated media, and weights; fix all findings in project-owned files.
- [ ] Commit as `docs: finalize public YOLOv5 reproduction repository`.

### Task 6: Final verification and publication

**Files:** All changed project files.

- [ ] Run focused dust/refine/Flask tests and record exact results.
- [ ] Run `python -m compileall methods apps scripts tests/dust`.
- [ ] Run both CLI `--help` commands.
- [ ] Run `git diff --check`, `git status --short`, secret/path scans, and tracked-large-file scan.
- [ ] Review the complete diff for accidental upstream, weight, dataset, output, and personal-file changes.
- [ ] Push the verified commits to `origin/main` without force pushing.

