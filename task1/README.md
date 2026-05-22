# Task 1: Dataset Inspection Tool

## Overview

This task uses a Python script to inspect the downloaded xView2/xBD dataset. The script checks the dataset structure, counts file types, identifies image and annotation files, and verifies whether image, label, and target files are correctly paired.

The script also includes a light annotation content check to better understand the JSON files before moving to the next tasks.

## Dataset Requirement

The dataset is not included in this repository because of its large size.

To run this task, download the xView2/xBD dataset separately and provide the local path to the downloaded dataset folder when running the script.

The expected dataset structure is:

```text
train_images_labels_targets/
└── train/
    ├── images/
    ├── labels/
    └── targets/
```

## Script

```text
inspect_dataset.py
```

The script performs the following checks:

- Recursively scans the dataset directory
- Counts total files
- Counts files by extension
- Identifies image files and annotation files
- Counts files inside `images/`, `labels/`, and `targets/`
- Checks for missing image-label-target pairs
- Checks whether JSON annotation files are readable
- Checks whether annotations contain `xy`, `lng_lat`, `wkt`, `feature_type`, and `subtype` fields

## How to Run

From the project root directory:

```bash
python task1/inspect_dataset.py --dataset_path "/path/to/train_images_labels_targets"
```

Replace `/path/to/train_images_labels_targets` with the actual path where the dataset is stored on your machine.

Example if the dataset is placed inside a `data/` folder in the project:

```bash
python task1/inspect_dataset.py --dataset_path "data/train_images_labels_targets"
```

Example from my local WSL setup:

```bash
python task1/inspect_dataset.py --dataset_path "/mnt/c/Users/basha/Downloads/QCRI - WorkTerm - 2026/Probation Task - 2 Weeks/train_images_labels_targets"
```

## Dataset Inspection Results

The script was tested on the downloaded xView2/xBD dataset subset and produced the following results:

```text
Total files: 16794

File type counts:
.json: 5598
.png: 11196

Folder counts:
images: 5598
labels: 5598
targets: 5598
```

## Pairing Check Results

```text
Images without labels: 0
Labels without images: 0
Images without targets: 0
Targets without images: 0
```

This shows that the image, label, and target files are consistently paired based on their filenames.

## Filename Matching Logic

Image and label files use matching base filenames, for example:

```text
socal-fire_00001340_post_disaster.png
socal-fire_00001340_post_disaster.json
```

Target files include an additional `_target` suffix:

```text
socal-fire_00001340_post_disaster_target.png
```

To avoid false mismatches, the script normalizes target filenames by removing the `_target` suffix before comparison.

## Annotation Content Check

As an additional verification step, the script inspected the JSON annotation files.

```text
Total JSON files: 5598
JSON read errors: 0
Files with xy annotations: 4566
Files with empty xy annotations: 1032
Files with lng_lat annotations: 4566
Total WKT objects: 325574
Average objects per JSON: 58.16
Maximum objects in one JSON: 1843
```

The annotation objects found in non-empty JSON files are building annotations represented as WKT polygons.

```text
Feature types found:
building: 325574
```

Damage subtype labels found:

```text
no-damage: 117426
minor-damage: 14980
major-damage: 14161
destroyed: 13227
un-classified: 2993
```

Some JSON files contain empty `xy` and `lng_lat` lists. These files are still valid annotation files but appear to have no labeled building objects.

## Notes

- The main Task 1 requirement was to inspect the dataset files and identify mismatches.
- The annotation content check was added as an extra verification step to better understand the JSON annotation structure.
- The dataset itself should be downloaded separately before running the script.
- The dataset appears suitable for the next tasks: annotation conversion, visualization, organization proposal, and data analysis.

## Conclusion

The dataset inspection confirmed that the downloaded xView2/xBD dataset subset is organized consistently. All image, label, and target files are paired correctly, and the JSON annotation files are readable.
