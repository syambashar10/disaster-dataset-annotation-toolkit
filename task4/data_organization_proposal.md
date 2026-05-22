# Task 4: Data Organization and Dataloader Integration Proposal

## Objective

The aim of this task is to propose a simple and scalable structure for organizing multiple disaster-related datasets. Initially, I considered a folder-based structure where all datasets would be organized into common folders such as `raw`, `processed`, and `metadata`.

After further discussion, I understood that for a larger general disaster dataset system, the main focus should not only be on changing or reorganizing dataset files manually. Instead, a better approach is to keep datasets mostly in their original format and use dataset-specific dataloaders to read them into a common internal data layer.

This is important because different disaster datasets may use different annotation formats, such as polygons, bounding boxes, masks, GeoJSON files, COCO-style annotations, or WKT geometries. A dataloader-based design would allow each dataset to be handled according to its original structure while still producing a consistent output for analysis, visualization, and model preparation.

---

## Initial Folder-Based Idea

My initial proposal was to organize each dataset using a structure like this:

```text
datasets/
└── dataset_name/
    ├── raw/
    │   ├── images/
    │   ├── annotations/
    │   └── targets/
    ├── processed/
    │   ├── standardized_annotations/
    │   ├── visualizations/
    │   └── statistics/
    ├── metadata/
    │   └── dataset_metadata.json
    └── README.md
```

This structure is still useful because it separates original data from generated files. The `raw/` folder keeps the downloaded dataset unchanged, while the `processed/` folder stores any outputs generated later, such as converted annotations, visualization results, or statistics.

However, this structure alone does not fully solve the problem of integrating multiple datasets with different annotation formats. For that reason, I think the folder structure should be combined with a dataloader-based approach.

---

## Updated Proposal: Dataloader-Based Integration

The main idea is that each dataset should have its own dataloader. The dataloader is responsible for reading the original dataset format and returning a common sample structure.

The workflow would be:

```text
Different raw disaster datasets
        ↓
Dataset-specific dataloaders
        ↓
Common internal data layer
        ↓
Visualization, statistics, analysis, and model preparation
```

For example:

```text
xBD / xView2 dataset
        ↓
XBDLoader
        ↓
Common sample format

COCO-style dataset
        ↓
COCOLoader
        ↓
Common sample format

Mask-based dataset
        ↓
MaskLoader
        ↓
Common sample format

GeoJSON dataset
        ↓
GeoJSONLoader
        ↓
Common sample format
```

This means the original datasets do not need to be forced into one physical format immediately. Instead, each loader understands the dataset-specific format and maps it into a shared internal representation.

---

## Proposed Project Structure

I propose the following structure for supporting both dataset storage and dataloader-based integration:

```text
project/
├── datasets/
│   └── dataset_name/
│       ├── raw/
│       │   ├── images/
│       │   ├── annotations/
│       │   └── targets/
│       ├── processed/
│       │   ├── common_data_layer/
│       │   ├── visualizations/
│       │   └── statistics/
│       ├── metadata/
│       │   └── dataset_metadata.json
│       └── README.md
│
├── loaders/
│   ├── base_loader.py
│   ├── xbd_loader.py
│   ├── coco_loader.py
│   ├── geojson_loader.py
│   └── mask_loader.py
│
└── schemas/
    └── common_sample_schema.json
```

In this structure, `datasets/` stores the actual dataset files, `loaders/` contains the code for reading different dataset formats, and `schemas/` defines the expected common output structure.

The `base_loader.py` file would define the common behavior that all loaders should follow. Dataset-specific loaders such as `xbd_loader.py`, `coco_loader.py`, or `mask_loader.py` would then implement the logic for reading each dataset type.

---

## Common Data Layer

The common data layer is the most important part of this proposal. It represents the standard structure that all dataloaders should return, regardless of the original dataset format.

A sample output from any dataloader could look like this:

```json
{
  "dataset_id": "xbd",
  "sample_id": "socal-fire_00001340_post_disaster",
  "image_path": "datasets/xbd/raw/images/socal-fire_00001340_post_disaster.png",
  "time_stage": "post_disaster",
  "disaster_type": "fire",
  "annotations": [
    {
      "object_id": "uid_001",
      "class": "building",
      "damage_class": "minor-damage",
      "geometry": {
        "type": "polygon",
        "coordinates": [
          [120.5, 240.0],
          [155.7, 240.0],
          [155.7, 282.1]
        ]
      },
      "bbox": [120.5, 240.0, 35.2, 42.1]
    }
  ],
  "metadata": {
    "image_width": 1024,
    "image_height": 1024,
    "coordinate_system": "pixel_xy",
    "source_format": "xBD WKT JSON"
  }
}
```

The purpose of this structure is to make downstream code independent of the original dataset format. Once the dataloader returns this common structure, the same visualization, analysis, or model training code can be used for all datasets.

---

## Handling Different Annotation Types

Different datasets may not provide the same type of annotation. Some may provide polygons, some may provide bounding boxes, some may provide masks, and some may provide geographic coordinates.

For this reason, I think the common data layer should support flexible geometry types instead of assuming only one annotation type at the beginning.

Examples:

### Polygon annotation

```json
"geometry": {
  "type": "polygon",
  "coordinates": [[x1, y1], [x2, y2], [x3, y3]]
}
```

### Bounding box annotation

```json
"geometry": {
  "type": "bbox",
  "coordinates": [xmin, ymin, width, height]
}
```

### Mask annotation

```json
"geometry": {
  "type": "mask",
  "mask_path": "datasets/example/raw/targets/image_mask.png"
}
```

### Geographic polygon annotation

```json
"geometry": {
  "type": "geo_polygon",
  "coordinates": [[longitude1, latitude1], [longitude2, latitude2]]
}
```

This keeps the design flexible. Later, after further discussion, the team can decide whether one selected annotation format should be used as the final standard, or whether the system should continue supporting multiple geometry types.

---

## Relation to Task 2

Task 2 can be seen as an early example of this idea. In Task 2, I converted xBD annotation files from their original WKT polygon format into a simpler standardized JSON structure.

For example, the original xBD format contains WKT polygons inside JSON files. The conversion extracted the building class, damage class, polygon coordinates, and derived bounding boxes.

In a dataloader-based system, this same logic could become part of an `XBDLoader`. Instead of only saving converted files, the loader could read the original xBD JSON and return the common data layer format directly.

This means the Task 2 conversion logic is still useful, but in the larger system it would become part of the dataset loading and mapping process.

---

## Metadata Schema

Each dataset should still include a minimal metadata file. The metadata helps describe the dataset and guides the dataloader.

Suggested metadata fields:

```text
dataset_id
dataset_name
source
version
description
disaster_types
data_type
image_format
annotation_format
target_format
coordinate_system
splits
classes
damage_classes
loader_name
processing_status
notes
```

The `loader_name` field is important because it tells the system which dataloader should be used for that dataset.

Example:

```json
{
  "dataset_id": "xbd",
  "dataset_name": "xView2 / xBD Disaster Damage Dataset",
  "annotation_format": "WKT polygons in JSON",
  "loader_name": "XBDLoader",
  "coordinate_system": {
    "xy": "image pixel coordinates",
    "lng_lat": "longitude and latitude coordinates"
  },
  "classes": ["building"],
  "damage_classes": [
    "no-damage",
    "minor-damage",
    "major-damage",
    "destroyed",
    "un-classified"
  ]
}
```

This allows the dataset to describe itself clearly and helps the system choose the correct loader.

---

## Naming Conventions

A consistent naming convention is still useful for matching related files such as images, annotations, targets, and processed outputs.

Recommended format:

```text
{disaster_name}_{image_id}_{time_stage}.{extension}
```

Examples:

```text
socal-fire_00001340_pre_disaster.png
socal-fire_00001340_post_disaster.png
socal-fire_00001340_post_disaster.json
socal-fire_00001340_post_disaster_target.png
```

For processed outputs:

```text
socal-fire_00001340_post_disaster_common.json
socal-fire_00001340_post_disaster_overlay.png
```

This naming style is useful because it keeps the disaster name, image ID, and time stage visible. It also helps scripts automatically match related files.

---

## Advantages of the Dataloader Approach

The dataloader-based approach is more scalable than only using a folder structure because it separates dataset storage from dataset interpretation.

The main advantages are:

- Raw datasets can remain unchanged.
- Each dataset can keep its original format.
- New datasets can be added by writing a new loader.
- Different annotation types can be mapped into one common data layer.
- The same visualization and analysis code can work across multiple datasets.
- Converted outputs can still be saved optionally for speed and reproducibility.

This approach also avoids creating one large script with many dataset-specific conditions. Instead, each dataset has its own loader, while all loaders follow the same expected output structure.

---

## Practical Recommendation

My recommendation is to keep the folder structure simple, but make the dataloader and common data layer the main design focus.

The folder structure should organize the data clearly, while the dataloader should handle the differences between datasets.

In practice, the system could work in two modes:

```text
Mode 1: Load dynamically
Raw dataset → dataloader → common data layer in memory
```

```text
Mode 2: Save processed output
Raw dataset → dataloader/converter → processed/common_data_layer/*.json
```

The first mode is useful when we want to avoid duplicating large files. The second mode is useful when we want faster reuse, debugging, or reproducible processed outputs.

---

## Conclusion

Overall, I think the improved approach should combine clear dataset organization with dataloader-based integration. The folder structure helps keep raw data, processed outputs, metadata, and documentation organized. However, the dataloader approach is what makes the system scalable for multiple datasets.

Since disaster datasets can have different annotation formats, each dataset should have a specific loader that maps its original format into a shared common data layer. This allows the larger system to support different datasets without manually changing every dataset into one fixed structure at the beginning.

