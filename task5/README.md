# Task 5: Data Analysis & Insights

## Overview

This task performs basic analysis on the xBD/xView2 annotation dataset. The goal is to understand the annotation distribution, identify imbalance, and generate simple visual insights.

The required analysis includes class distribution and number of annotations per image. I also included damage class distribution because xBD/xView2 is focused on disaster damage assessment.

## Input Data

The analysis uses annotation JSON files from:

```text
train_images_labels_targets/train/labels/

The dataset is not included in this repository due to its large size. The dataset path should be updated locally before running the script or notebook.

Files
task5/
├── README.md
├── analyze_annotations.py
├── task5_data_analysis.ipynb
└── outputs/
    ├── analysis_summary.md
    ├── annotation_analysis_summary.json
    ├── annotations_per_image.csv
    ├── annotations_per_image_histogram.png
    ├── class_distribution.png
    ├── damage_class_distribution.png
    └── empty_annotation_files.json
Analysis Performed

The analysis computes:

class distribution using feature_type,
damage class distribution using subtype,
number of annotations per image,
empty annotation files,
summary statistics and visualizations.

If an annotation does not contain a damage subtype, it is counted as no_damage_label.

## Results Summary
Annotation files analyzed: 5,598
Total annotations: 325,574
Non-empty annotation files: 4,566
Empty annotation files: 1,032
Minimum annotations per image: 0
Maximum annotations per image: 1,843
Average annotations per image: 58.16
Average annotations per non-empty image: 71.3
Read errors: 0
Main Findings

The dataset contains one main object class:

building: 325,574

Damage class distribution:

no_damage_label: 162,787
no-damage: 117,426
minor-damage: 14,980
major-damage: 14,161
destroyed: 13,227
un-classified: 2,993

The class distribution confirms that the dataset is building-focused. The damage labels are imbalanced, with most annotations either having no damage label or being marked as no-damage. Damaged categories such as minor-damage, major-damage, and destroyed are much smaller.

## Visualizations

The notebook and script generate:

outputs/class_distribution.png
outputs/damage_class_distribution.png
outputs/annotations_per_image_histogram.png

The class distribution chart satisfies the task requirement, while the damage distribution and annotations-per-image histogram provide more useful dataset insights.

How to Run

From the project root:

python task5/analyze_annotations.py \
  --labels_dir "/path/to/train_images_labels_targets/train/labels" \
  --output_dir task5/outputs

The notebook version can be opened from:

task5/task5_data_analysis.ipynb


## Conclusion

Task 5 shows that the dataset is highly focused on building annotations, has clear damage-class imbalance, and contains strong variation in annotation density across images. These findings are important for future dataset splitting, sampling, analysis, and model training.

