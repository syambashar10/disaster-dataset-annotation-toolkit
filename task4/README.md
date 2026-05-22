# Task 4: Data Organization and Dataloader Integration Proposal

## Overview

This task proposes a scalable way to organize and integrate multiple disaster datasets.

The proposal was updated from a simple folder-based organization into a dataloader-based approach. The main idea is that different datasets can remain in their original formats, while dataset-specific dataloaders map them into one common internal data layer.

## Deliverables

- `data_organization_proposal.md`
- `example_metadata.json`

## Key Idea

Different disaster datasets may use different annotation formats, such as polygons, bounding boxes, masks, GeoJSON, COCO annotations, or WKT geometries.

Instead of manually forcing all datasets into one physical format, each dataset can have a loader responsible for reading its original format and returning a common sample structure.

```text
Raw dataset
    ↓
Dataset-specific dataloader
    ↓
Common data layer
    ↓
Visualization / statistics / analysis / model preparation

