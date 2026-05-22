from pathlib import Path
from collections import Counter
import argparse
import json

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tif", ".tiff"}
ANNOTATION_EXTENSIONS = {".json", ".geojson"}


def scan_files(dataset_path):
    """Recursively scan dataset and separate image/annotation files."""
    all_files = [p for p in dataset_path.rglob("*") if p.is_file()]
    file_counts = Counter(p.suffix.lower() for p in all_files)

    image_files = [p for p in all_files if p.suffix.lower() in IMAGE_EXTENSIONS]
    annotation_files = [p for p in all_files if p.suffix.lower() in ANNOTATION_EXTENSIONS]

    return all_files, image_files, annotation_files, file_counts


def count_by_folder(dataset_path):
    """Count files in expected xView2 folders."""
    folder_counts = {}

    for folder in ["images", "labels", "targets"]:
        folder_path = dataset_path / "train" / folder

        if folder_path.exists():
            folder_counts[folder] = len([p for p in folder_path.rglob("*") if p.is_file()])
        else:
            folder_counts[folder] = "Folder not found"

    return folder_counts


def normalize_image_name(path):
    return path.stem


def normalize_target_name(path):
    return path.stem.replace("_target", "")


def normalize_annotation_name(path):
    return path.stem


def find_mismatches(dataset_path):
    """Check image-label-target pairing based on filenames."""
    images_dir = dataset_path / "train" / "images"
    labels_dir = dataset_path / "train" / "labels"
    targets_dir = dataset_path / "train" / "targets"

    image_files = list(images_dir.glob("*.png")) if images_dir.exists() else []
    label_files = list(labels_dir.glob("*.json")) if labels_dir.exists() else []
    target_files = list(targets_dir.glob("*.png")) if targets_dir.exists() else []

    image_names = {normalize_image_name(p) for p in image_files}
    label_names = {normalize_annotation_name(p) for p in label_files}
    target_names = {normalize_target_name(p) for p in target_files}

    return {
        "images_without_labels": sorted(image_names - label_names),
        "labels_without_images": sorted(label_names - image_names),
        "images_without_targets": sorted(image_names - target_names),
        "targets_without_images": sorted(target_names - image_names),
    }


def inspect_sample_annotation(annotation_files):
    """Inspect one JSON file to understand its main structure."""
    if not annotation_files:
        return None

    sample_file = annotation_files[0]

    try:
        with open(sample_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        sample_info = {
            "sample_file": str(sample_file),
            "top_level_keys": list(data.keys()),
        }

        if "features" in data:
            sample_info["feature_keys"] = list(data["features"].keys())

        if "metadata" in data:
            sample_info["metadata_keys"] = list(data["metadata"].keys())

        return sample_info

    except Exception as e:
        return {
            "sample_file": str(sample_file),
            "error": str(e),
        }


def inspect_annotation_content(annotation_files):
    """
    Light inspection of all JSON annotation files.
    This checks whether JSON files are readable and whether they contain
    xy/lng_lat features, WKT polygon fields, feature types, and damage labels.
    """
    read_errors = 0
    files_with_xy = 0
    files_with_empty_xy = 0
    files_with_lng_lat = 0
    total_wkt_objects = 0

    feature_types = Counter()
    subtypes = Counter()
    property_keys = Counter()
    object_counts = []

    for file in annotation_files:
        try:
            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)

            features = data.get("features", {})
            xy_features = features.get("xy", [])
            lng_lat_features = features.get("lng_lat", [])

            object_counts.append(len(xy_features))

            if len(xy_features) > 0:
                files_with_xy += 1
            else:
                files_with_empty_xy += 1

            if len(lng_lat_features) > 0:
                files_with_lng_lat += 1

            for obj in xy_features:
                if "wkt" in obj:
                    total_wkt_objects += 1

                properties = obj.get("properties", {})

                for key in properties.keys():
                    property_keys[key] += 1

                if "feature_type" in properties:
                    feature_types[properties["feature_type"]] += 1

                if "subtype" in properties:
                    subtypes[properties["subtype"]] += 1

        except Exception:
            read_errors += 1

    average_objects = 0
    max_objects = 0

    if object_counts:
        average_objects = round(sum(object_counts) / len(object_counts), 2)
        max_objects = max(object_counts)

    return {
        "total_json_files": len(annotation_files),
        "json_read_errors": read_errors,
        "files_with_xy_annotations": files_with_xy,
        "files_with_empty_xy_annotations": files_with_empty_xy,
        "files_with_lng_lat_annotations": files_with_lng_lat,
        "total_wkt_objects": total_wkt_objects,
        "average_objects_per_json": average_objects,
        "maximum_objects_in_one_json": max_objects,
        "property_keys_found": dict(property_keys),
        "feature_types_found": dict(feature_types),
        "damage_subtypes_found": dict(subtypes),
    }


def print_sample_list(title, items, limit=5):
    print(f"{title}: {len(items)}")
    for item in items[:limit]:
        print(f"  - {item}")


def main():
    parser = argparse.ArgumentParser(description="Inspect xView2/xBD dataset.")
    parser.add_argument("--dataset_path", required=True, help="Path to dataset folder")
    args = parser.parse_args()

    dataset_path = Path(args.dataset_path)

    if not dataset_path.exists():
        print(f"ERROR: Path does not exist: {dataset_path}")
        return

    all_files, image_files, annotation_files, file_counts = scan_files(dataset_path)
    folder_counts = count_by_folder(dataset_path)
    mismatches = find_mismatches(dataset_path)
    sample_info = inspect_sample_annotation(annotation_files)
    annotation_content = inspect_annotation_content(annotation_files)

    print("\n========== TASK 1: DATASET INSPECTION REPORT ==========")
    print(f"Dataset path: {dataset_path}")
    print(f"Total files: {len(all_files)}")

    print("\n--- File type counts ---")
    for ext, count in sorted(file_counts.items()):
        print(f"{ext}: {count}")

    print("\n--- Folder counts ---")
    for folder, count in folder_counts.items():
        print(f"{folder}: {count}")

    print("\n--- Main counts ---")
    print(f"Image files found: {len(image_files)}")
    print(f"Annotation files found: {len(annotation_files)}")

    print("\n--- Pairing / mismatch checks ---")
    print_sample_list("Images without labels", mismatches["images_without_labels"])
    print_sample_list("Labels without images", mismatches["labels_without_images"])
    print_sample_list("Images without targets", mismatches["images_without_targets"])
    print_sample_list("Targets without images", mismatches["targets_without_images"])

    print("\n--- Sample annotation structure ---")
    print(sample_info)

    print("\n--- Annotation content check ---")
    print(f"Total JSON files: {annotation_content['total_json_files']}")
    print(f"JSON read errors: {annotation_content['json_read_errors']}")
    print(f"Files with xy annotations: {annotation_content['files_with_xy_annotations']}")
    print(f"Files with empty xy annotations: {annotation_content['files_with_empty_xy_annotations']}")
    print(f"Files with lng_lat annotations: {annotation_content['files_with_lng_lat_annotations']}")
    print(f"Total WKT objects: {annotation_content['total_wkt_objects']}")
    print(f"Average objects per JSON: {annotation_content['average_objects_per_json']}")
    print(f"Maximum objects in one JSON: {annotation_content['maximum_objects_in_one_json']}")
    print(f"Property keys found: {annotation_content['property_keys_found']}")
    print(f"Feature types found: {annotation_content['feature_types_found']}")
    print(f"Damage subtypes found: {annotation_content['damage_subtypes_found']}")

    print("\nConclusion:")
    if all(len(v) == 0 for v in mismatches.values()):
        print("All image, label, and target files appear to be correctly paired.")
    else:
        print("Some mismatches were found. Review the mismatch lists above.")

    print("\nInspection complete.")


if __name__ == "__main__":
    main()

