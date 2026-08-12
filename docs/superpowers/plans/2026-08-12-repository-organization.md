# YOLOv5 Dust Detection Repository Organization Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce a clean, documented, testable `dust-detection-yolov5` repository for the YOLOv5 comparison experiment and its `refine` tracking pipeline.

**Architecture:** Preserve upstream YOLOv5 layout where imports depend on it, isolate paper-specific code through documentation and tests, and exclude generated assets through Git ignore rules. Keep local experiment assets in place while committing only reproducible source and configuration files.

**Tech Stack:** Python, PyTorch, NumPy, SciPy, YOLOv5, pytest, Git, GitHub Desktop

## Global Constraints

- Do not delete datasets, weights, results, images, videos, logs, archives, IDE settings, or unknown experiment files.
- Preserve the YOLOv5-specific `refine` implementation and experimental thresholds.
- Cite `bochinski/iou-tracker` and retain its MIT copyright notice.
- Do not publish generated assets, caches, secrets, or machine-specific files.
- Use explicit Git paths and inspect the complete index before every commit.

---

### Task 1: Establish repository boundaries

**Files:**
- Modify: `.gitignore`
- Create: `LOCAL_ASSETS.md`

**Interfaces:**
- Consumes: current top-level directory inventory
- Produces: documented local-only directory contract and Git exclusion rules

- [ ] Inventory every root file and directory by purpose and size.
- [ ] Add exact ignore entries for weights, datasets, training outputs, result folders, caches, IDE settings, logs, archives, and local media.
- [ ] Write `LOCAL_ASSETS.md` with the existing local paths and the expected placement of non-versioned assets.
- [ ] Run `git check-ignore -v` against representative files and confirm source/config files remain eligible.

### Task 2: Document ownership and reproducibility

**Files:**
- Modify: `README.md`
- Create: `NOTICE.md`
- Create: `docs/chapter-4-algorithm.md`

**Interfaces:**
- Consumes: paper Chapter 4, YOLOv5 upstream metadata, iou-tracker MIT license
- Produces: public project overview, attribution, comparison relationship, and reproduction instructions

- [ ] Replace the repository landing section with the dust-detection purpose, YOLOv8 comparison link placeholder, and paper context.
- [ ] Document installation, data/weight placement, training, validation, inference, and `refine` integration using commands that exist in this tree.
- [ ] Add `NOTICE.md` with YOLOv5 and iou-tracker URLs, license names, TU Berlin copyright, and modification statement.
- [ ] Explain DTM, FRM, ADM, GhostConv/C3Ghost, CBAM, and the `refine` file-to-module mapping in `docs/chapter-4-algorithm.md`.
- [ ] Verify every referenced command and path with `Test-Path` or command `--help`.

### Task 3: Stabilize and test `refine`

**Files:**
- Modify: `refine/__init__.py`
- Modify: `refine/iou_giou_matching.py`
- Modify: `refine/track.py`
- Modify: `refine/Tracker.py`
- Modify: `refine/TSYDD.py`
- Modify: `refine/PPMove.py`
- Modify: `refine/refine_box.py`
- Create: `tests/test_refine.py`

**Interfaces:**
- Consumes: detections shaped as `[x1, y1, x2, y2, confidence, class_id]`
- Produces: importable `refine` package, IoU/GIoU matching, tracker updates, and filtered detections

- [ ] Write tests for identical/disjoint IoU, finite GIoU, track creation/update/deletion, and tensor row filtering.
- [ ] Run `pytest tests/test_refine.py -v` and record the initial failures.
- [ ] Change package imports to relative imports and add concise UTF-8 module/API documentation without changing thresholds.
- [ ] Add safe zero-union handling in IoU/GIoU only if the test exposes division by zero.
- [ ] Run `pytest tests/test_refine.py -v` and require all tests to pass.

### Task 4: Classify entry points without breaking upstream layout

**Files:**
- Create: `docs/script-inventory.md`
- Modify: only scripts whose imports are broken by verified moves

**Interfaces:**
- Consumes: root scripts and their import graph
- Produces: authoritative classification of upstream, paper experiment, deployment, utility, and local-only scripts

- [ ] Map Python imports with `rg` and syntax-tree inspection.
- [ ] Keep standard YOLOv5 entry points at root and document them.
- [ ] Move only self-contained personal examples to `examples/dust/` after confirming callers; update imports and README paths in the same change.
- [ ] Leave ambiguous scripts in place and label them in `docs/script-inventory.md` rather than guessing.
- [ ] Run Python compilation for every moved or modified script.

### Task 5: Initialize and validate the publication repository

**Files:**
- Create: `.git/` through `git init`
- Modify: documentation only if validation finds inaccurate paths

**Interfaces:**
- Consumes: cleaned publication file set
- Produces: local `main` branch ready for GitHub Desktop publication

- [ ] Initialize Git with default branch `main`.
- [ ] Inspect `git status --short`, staged extensions, largest staged files, and tracked ignored files.
- [ ] Run `python -m compileall refine tests` and `pytest tests/test_refine.py -v`.
- [ ] Stage only the reviewed publication set and commit `chore: organize YOLOv5 dust detection research code`.
- [ ] Recheck that no `.pt`, dataset image, generated result, archive, log, cache, or secret is committed.
- [ ] Open the repository in GitHub Desktop and publish it as `dust-detection-yolov5` without rewriting the local files.

