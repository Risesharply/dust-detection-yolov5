# YOLOv5 Python File Organization Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Move personal YOLOv5 scripts into clear current-example and legacy directories, remove one verified duplicate, and preserve working import paths.

**Architecture:** Keep upstream entry points at repository root, keep `refine/` as the canonical tracker, and classify personal scripts by responsibility. Archive incompatible snapshots rather than rewriting their behavior.

**Tech Stack:** Python, YOLOv5, PyTorch, Git

## Global Constraints

- Preserve `train.py`, `val.py`, `detect.py`, `export.py`, `benchmarks.py`, and `hubconf.py` at root.
- Delete only `calcu_v/refine_box.py`, after rechecking its exact hash and callers.
- Do not change tracking thresholds or algorithm semantics.
- Do not add weights, datasets, outputs, media, or caches.

---

### Task 1: Lock the move map

**Files:**
- Modify: `docs/script-inventory.md`

**Interfaces:**
- Consumes: root-script import graph and exact duplicate report
- Produces: one documented destination for every personal root script

- [ ] Record current-entry, utility, visualization, web, and legacy destinations.
- [ ] Recheck callers of each module imported by another root script.
- [ ] Recheck the SHA-256 equality and zero callers of `calcu_v/refine_box.py`.

### Task 2: Move current examples and utilities

**Files:**
- Move: current inference scripts to `examples/dust/inference/`
- Move: current service scripts to `examples/dust/web/`
- Move: visualization scripts to `examples/dust/visualization/`
- Move: standalone tools to `examples/dust/utilities/`

**Interfaces:**
- Consumes: repository-root execution context
- Produces: categorized scripts whose local imports resolve from repository root

- [ ] Move files with `git mv` according to the inventory.
- [ ] Update imports between moved current scripts to package-qualified paths.
- [ ] Add `__init__.py` files needed for module execution.
- [ ] Compile all current example files.

### Task 3: Archive legacy snapshots and remove the duplicate

**Files:**
- Move: old root tracker files to `archive/legacy/refine-root/`
- Move: dated, `ori`, and `test` snapshots to `archive/legacy/`
- Delete: `calcu_v/refine_box.py`

**Interfaces:**
- Consumes: legacy scripts and duplicate verification
- Produces: recoverable Git history with a clean root directory

- [ ] Move legacy files with `git mv` without rewriting algorithm behavior.
- [ ] Delete only the verified duplicate with `git rm`.
- [ ] Compile the archive and record external dependency failures separately.

### Task 4: Verify, document, commit, and push

**Files:**
- Modify: `README.md`
- Modify: `docs/script-inventory.md`

**Interfaces:**
- Consumes: final directory tree
- Produces: published, documented organization change

- [ ] Update README commands and script inventory paths.
- [ ] Run focused `refine` tests, compile checks, root-file audit, and forbidden-file audit.
- [ ] Commit `refactor: organize YOLOv5 experiment scripts`.
- [ ] Push `main` to `origin` and verify remote synchronization.
