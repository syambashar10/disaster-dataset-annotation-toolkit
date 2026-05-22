# Disaster Dataset Annotation Toolkit

## Overview

This repository contains a Python-based toolkit for working with disaster-related satellite image annotation datasets.

The project focuses on inspecting dataset structure, parsing annotation files, converting annotations into a simplified format, visualizing building-level annotations, proposing scalable dataset organization, and generating basic dataset insights.

The work was tested using an xBD/xView2-style disaster damage assessment dataset, but the overall workflow is designed to be extendable to other disaster datasets with different annotation formats.

## Project Goals

The main goals of this project are to:

- inspect and validate geospatial image datasets,
- understand annotation formats such as JSON, WKT polygons, bounding boxes, and masks,
- convert dataset-specific annotations into a simpler common structure,
- visualize building footprints and damage labels on satellite imagery,
- propose a scalable dataset organization and dataloader approach,
- perform basic annotation analysis and identify dataset imbalance.

## Repository Structure

```text
disaster-dataset-annotation-toolkit/
├── README.md
├── requirements.txt
├── task1/
├── task2/
├── task3/
├── task4/
└── task5/
```

## Dataset Note

The dataset is not included in this repository due to its large size.

The expected dataset structure is:

```text
train_images_labels_targets/
└── train/
    ├── images/
    ├── labels/
    └── targets/
```

The scripts and notebooks use local dataset paths, so the path should be updated before running.

## Task 1: Dataset Inspection

This module inspects the dataset structure and checks file consistency.

It performs:

- recursive folder scanning,
- image and annotation file detection,
- file type counting,
- image-label-target matching,
- JSON annotation structure inspection.

Main files:

```text
task1/inspect_dataset.py
task1/summarize_json_structure.py
task1/inspect_dataset.ipynb
```

Example command:

```bash
python task1/inspect_dataset.py \
  --dataset_path "/path/to/train_images_labels_targets"
```

## Task 2: Annotation Parsing and Conversion

This module converts xBD/xView2 annotation JSON files into a simplified standardized format.

It extracts:

- object class,
- damage class,
- WKT polygon coordinates,
- derived bounding boxes,
- image-level metadata.

The bounding box format used is COCO-style:

```text
[xmin, ymin, width, height]
```

Main files:

```text
task2/convert_annotations.py
task2/annotation_conversion.ipynb
task2/outputs/
```

Example command:

```bash
python task2/convert_annotations.py \
  --annotation_path "/path/to/annotation.json" \
  --output_path "task2/outputs/example_output.json"
```

## Task 3: Annotation Visualization

This module visualizes building annotations on satellite images.

It supports:

- polygon overlays,
- bounding box overlays,
- damage label display,
- color-coded damage classes,
- output image generation.

Damage label colors:

```text
green  = no-damage
yellow = minor-damage
orange = major-damage
red    = destroyed
gray   = un-classified
blue   = no_damage_label
```

Main files:

```text
task3/task3_annotation_visualization.ipynb
task3/observations.md
task3/outputs/
```

## Task 4: Data Organization and Dataloader Proposal

This module proposes a scalable structure for organizing multiple disaster datasets.

The proposal focuses on:

- folder structure,
- naming conventions,
- metadata schema,
- dataset-specific dataloaders,
- a common internal data layer.

The main design idea is:

```text
Different raw disaster datasets
        ↓
Dataset-specific dataloaders
        ↓
Common internal data layer
        ↓
Visualization, statistics, analysis, and model preparation
```

Main files:

```text
task4/data_organization_proposal.md
task4/example_metadata.json
```

## Task 5: Data Analysis and Insights

This module performs basic analysis on the annotation dataset.

It computes:

- class distribution,
- damage class distribution,
- number of annotations per image,
- empty annotation files,
- annotation density statistics.

It also generates visualizations such as bar charts and histograms.

Main files:

```text
task5/analyze_annotations.py
task5/task5_data_analysis.ipynb
task5/outputs/
```

Example command:

```bash
python task5/analyze_annotations.py \
  --labels_dir "/path/to/train_images_labels_targets/train/labels" \
  --output_dir task5/outputs
```

## Key Findings from the Sample Dataset

From the tested xBD/xView2-style dataset:

- The dataset is building-focused.
- All analyzed objects belong to the `building` class.
- Damage labels are imbalanced.
- Many annotations are either `no_damage_label` or `no-damage`.
- Damaged classes such as `minor-damage`, `major-damage`, and `destroyed` are much smaller.
- Annotation density varies strongly between image tiles.

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Technologies Used

- Python
- JSON
- pathlib
- argparse
- matplotlib
- Pillow
- Jupyter Notebook

## Future Improvements

Possible future improvements include:

- adding formal dataloader classes,
- supporting COCO, GeoJSON, YOLO, and mask-based datasets,
- adding automated dataset validation reports,
- supporting cloud-based dataset storage,
- building a common annotation schema for multiple disaster datasets,
- adding model-ready export formats.

## Notes

This repository does not include large datasets or generated full conversion outputs.

The goal of this project is to demonstrate a practical workflow for understanding, processing, visualizing, organizing, and analyzing disaster-related annotation datasets.

