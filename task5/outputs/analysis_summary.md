# Task 5: Data Analysis & Insights Summary

## Overview

This analysis was performed on the xBD/xView2 annotation JSON files. The goal was to compute basic annotation statistics, including class distribution and number of annotations per image.

Damage class distribution was also included because the dataset is focused on disaster damage assessment.

## Dataset Summary

- Annotation files analyzed: 5,598
- Total annotations: 325,574
- Non-empty annotation files: 4,566
- Empty annotation files: 1,032
- Minimum annotations per image: 0
- Maximum annotations per image: 1,843
- Average annotations per image: 58.16
- Average annotations per non-empty image: 71.3
- Read errors: 0

## Class Distribution

The dataset contains one main object class:

- building: 325,574

This confirms that the dataset is focused on building-level annotation rather than multiple object categories.

## Damage Class Distribution

- no_damage_label: 162,787
- no-damage: 117,426
- minor-damage: 14,980
- major-damage: 14,161
- destroyed: 13,227
- un-classified: 2,993

The `no_damage_label` category represents annotations where no damage subtype was available. This is likely connected to pre-disaster building annotations or annotations without assigned damage labels.

## Key Observations

- The dataset is highly focused on buildings, with all 325,574 annotations belonging to the `building` class.
- The damage label distribution is imbalanced. Most annotations are either `no_damage_label` or `no-damage`, while damaged categories such as `minor-damage`, `major-damage`, and `destroyed` are much smaller.
- There are 1,032 empty annotation files, meaning some image tiles contain no annotated buildings.
- Annotation density varies significantly across images. Some files contain no annotations, while the maximum annotation count in one image is 1,843.
- The average number of annotations per image is 58.16, but among non-empty images it increases to 71.3.
- The imbalance in damage classes and annotation density should be considered in future model training, sampling strategy, or dataset splitting.

## Notes

The class distribution chart is required for the task, but it is less informative because the dataset contains only one object class. The damage class distribution and annotations-per-image histogram provide more useful insight for disaster damage assessment.

