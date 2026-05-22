# Task 2: Annotation Parsing and Transformation

## Overview

This task converts xView2/xBD JSON annotation files into a simplified standardized JSON format. The original annotations store building objects as WKT polygons inside `features.xy`. The script parses these polygons, extracts object information, and derives bounding boxes.

## Dataset Requirement

The dataset is not included in this repository because of its large size.  
Download the xView2/xBD dataset separately and provide the local path when running the script.

Expected structure:

```text
train_images_labels_targets/
└── train/
    ├── images/
    ├── labels/
    └── targets/
```

For this task, the script uses JSON files from:

```text
train_images_labels_targets/train/labels/
```

## Script

```text
convert_annotations.py
```

The script can:

- Convert one annotation JSON file
- Convert a full folder of JSON annotation files
- Parse WKT polygon strings
- Derive bounding boxes from polygons
- Handle empty annotation files safely

## Input Format

The original xView2/xBD annotation format contains:

```text
features.xy
features.lng_lat
metadata
```

For this task, `features.xy` is used because it contains image pixel coordinates.

Example original object:

```json
{
  "properties": {
    "feature_type": "building",
    "subtype": "no-damage",
    "uid": "object-id"
  },
  "wkt": "POLYGON ((x1 y1, x2 y2, x3 y3))"
}
```

## Output Format

The converted format is:

```json
{
  "image_id": "example",
  "source_annotation": "example.json",
  "metadata": {
    "disaster": "example",
    "disaster_type": "fire",
    "capture_date": "date",
    "width": 1024,
    "height": 1024
  },
  "objects": [
    {
      "class": "building",
      "damage_class": "no-damage",
      "uid": "object-id",
      "bbox": [x, y, width, height],
      "polygon": [[x1, y1], [x2, y2]]
    }
  ],
  "conversion_summary": {
    "total_original_objects": 1,
    "converted_objects": 1,
    "skipped_objects": 0
  }
}
```

## Bounding Box Assumption

The original annotations provide polygons, not bounding boxes.  
Bounding boxes are derived from polygon coordinates using:

```text
xmin = minimum x
ymin = minimum y
xmax = maximum x
ymax = maximum y

width = xmax - xmin
height = ymax - ymin
bbox = [xmin, ymin, width, height]
```

## How to Run

Run from the project root directory.

### Convert one annotation file

```bash
python task2/convert_annotations.py --annotation_path "/path/to/train_images_labels_targets/train/labels/sample.json" --output_path "task2/outputs/example_output.json"
```

### Convert a full labels folder

```bash
python task2/convert_annotations.py --labels_dir "/path/to/train_images_labels_targets/train/labels" --output_dir "task2/outputs/converted_all"
```

Replace `/path/to/train_images_labels_targets` with the actual dataset path on your machine.

## Results

The script was tested on both a non-empty annotation file and an empty annotation file.

Example non-empty file result:

```text
Original objects: 10
Converted objects: 10
Skipped objects: 0
```

Full folder conversion result:

```text
Files converted: 5598
Objects converted: 325574
Objects skipped: 0
Output files generated: 5598
```

## Empty Annotation Handling

Some JSON files contain empty `xy` lists. These are valid files with no labeled building objects.

For these cases, the output contains:

```json
"objects": []
```

## Assumptions

- `features.xy` is used because it contains image pixel coordinates.
- `features.lng_lat` is not used for bbox calculation because it contains geographic coordinates.
- Missing `subtype` values are saved as `null`.
- Invalid or missing WKT objects are skipped and counted in `conversion_summary`.

## Notebook

A Jupyter notebook is also included for demonstration:

```text
task2_annotation_conversion.ipynb
```

It shows the original annotation format, the converted format, and before/after examples.

## Conclusion

Task 2 successfully converts xView2/xBD polygon-based annotations into a simplified JSON format containing image metadata, object class, damage class, polygon points, and derived bounding boxes.
