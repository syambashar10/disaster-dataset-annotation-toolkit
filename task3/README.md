# Task 3: Annotation Visualization and Interpretation

## Overview

This task visualizes xView2/xBD annotations on sample satellite images. The annotations used here come from the standardized JSON outputs generated in Task 2.

The goal is to overlay building annotations on images using polygons, bounding boxes, and damage labels where available.

## Notebook

```text
task3_annotation_visualization.ipynb
```

The notebook demonstrates:

- loading sample satellite images,
- loading converted annotation JSON files from Task 2,
- drawing building polygons,
- drawing derived bounding boxes,
- displaying damage labels for selected post-disaster examples,
- saving output visualization images.

## Input Data

The notebook uses:

```text
train_images_labels_targets/train/images/
task2/outputs/converted_all/
```

The original dataset is not included in this repository because of its large size.  
To run the notebook, update the `DATASET_PATH` variable to point to the local dataset location.

## Output Images

Generated visualization images are saved in:

```text
task3/outputs/
```

Example outputs include overlays with:

- polygons and bounding boxes,
- damage labels for selected damaged buildings,
- cleaner overlays without labels to reduce visual clutter.

## Observations

A short observations file is included:

```text
observations.md
```

Key observations:

- The dataset represents pre-disaster and post-disaster satellite imagery with building-level annotations.
- Building annotations are represented as polygon footprints.
- Bounding boxes are visualized using the derived boxes from Task 2.
- Post-disaster images may contain damage labels such as `minor-damage`, `major-damage`, `destroyed`, `no-damage`, and `un-classified`.
- Some images can become visually crowded when many annotations or text labels are shown.

## Conclusion

Task 3 successfully visualizes sample annotations on satellite images. The notebook confirms that the standardized outputs from Task 2 can be used to display building polygons, derived bounding boxes, and damage labels on the original images.

