from pathlib import Path
import argparse
import json
import re


def parse_wkt_polygon(wkt):
    """
    Convert a WKT POLYGON string into a list of [x, y] points.

    Example:
    POLYGON ((10 20, 30 40, 50 60))

    Output:
    [[10, 20], [30, 40], [50, 60]]
    """
    if not isinstance(wkt, str) or not wkt.startswith("POLYGON"):
        return []

    match = re.search(r"\(\((.*?)\)\)", wkt)

    if not match:
        return []

    coordinate_text = match.group(1)
    polygon_points = []

    for pair in coordinate_text.split(","):
        values = pair.strip().split()

        if len(values) >= 2:
            try:
                x = float(values[0])
                y = float(values[1])
                polygon_points.append([round(x, 2), round(y, 2)])
            except ValueError:
                continue

    return polygon_points


def polygon_to_bbox(polygon_points):
    """
    Convert polygon points into bounding box format.

    Formula:
    xmin = min(x values)
    ymin = min(y values)
    xmax = max(x values)
    ymax = max(y values)

    bbox = [xmin, ymin, width, height]
    width = xmax - xmin
    height = ymax - ymin
    """
    if not polygon_points:
        return None

    x_values = [point[0] for point in polygon_points]
    y_values = [point[1] for point in polygon_points]

    xmin = min(x_values)
    ymin = min(y_values)
    xmax = max(x_values)
    ymax = max(y_values)

    width = xmax - xmin
    height = ymax - ymin

    return [
        round(xmin, 2),
        round(ymin, 2),
        round(width, 2),
        round(height, 2),
    ]


def convert_single_annotation(annotation_path):
    """
    Convert one xView2/xBD JSON annotation file into a simplified format.
    The script uses features.xy because those coordinates are image pixel coordinates.
    """
    annotation_path = Path(annotation_path)

    with open(annotation_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    metadata = data.get("metadata", {})
    features = data.get("features", {})
    xy_annotations = features.get("xy", [])

    image_name = metadata.get("img_name", annotation_path.name)
    image_id = Path(image_name).stem

    converted_data = {
        "image_id": image_id,
        "source_annotation": annotation_path.name,
        "metadata": {
            "disaster": metadata.get("disaster"),
            "disaster_type": metadata.get("disaster_type"),
            "capture_date": metadata.get("capture_date"),
            "width": metadata.get("width"),
            "height": metadata.get("height"),
        },
        "objects": [],
        "conversion_summary": {
            "total_original_objects": len(xy_annotations),
            "converted_objects": 0,
            "skipped_objects": 0,
        },
    }

    for annotation_object in xy_annotations:
        properties = annotation_object.get("properties", {})
        wkt = annotation_object.get("wkt")

        polygon = parse_wkt_polygon(wkt)
        bbox = polygon_to_bbox(polygon)

        # If a polygon is missing or invalid, it cannot be converted into a bbox.
        if bbox is None:
            converted_data["conversion_summary"]["skipped_objects"] += 1
            continue

        converted_object = {
            "class": properties.get("feature_type", "unknown"),
            "damage_class": properties.get("subtype", None),
            "uid": properties.get("uid", None),
            "bbox": bbox,
            "polygon": polygon,
        }

        converted_data["objects"].append(converted_object)
        converted_data["conversion_summary"]["converted_objects"] += 1

    return converted_data


def save_json(data, output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def convert_folder(labels_dir, output_dir):
    """
    Convert all JSON annotation files inside a labels folder.
    This is extra functionality so the script can handle more than one file.
    """
    labels_dir = Path(labels_dir)
    output_dir = Path(output_dir)

    json_files = sorted(labels_dir.glob("*.json"))

    total_files = 0
    total_objects = 0
    total_skipped = 0

    for annotation_file in json_files:
        converted = convert_single_annotation(annotation_file)

        output_file = output_dir / f"{annotation_file.stem}_converted.json"
        save_json(converted, output_file)

        total_files += 1
        total_objects += converted["conversion_summary"]["converted_objects"]
        total_skipped += converted["conversion_summary"]["skipped_objects"]

    return {
        "files_converted": total_files,
        "objects_converted": total_objects,
        "objects_skipped": total_skipped,
        "output_dir": str(output_dir),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Convert xView2/xBD JSON annotations into a simplified standardized format."
    )

    parser.add_argument(
        "--annotation_path",
        help="Path to one annotation JSON file"
    )

    parser.add_argument(
        "--output_path",
        help="Path to save one converted JSON file"
    )

    parser.add_argument(
        "--labels_dir",
        help="Path to a folder containing multiple JSON annotation files"
    )

    parser.add_argument(
        "--output_dir",
        help="Path to save converted JSON files when converting a folder"
    )

    args = parser.parse_args()

    if args.annotation_path and args.output_path:
        converted = convert_single_annotation(args.annotation_path)
        save_json(converted, args.output_path)

        print("\n========== TASK 2: ANNOTATION CONVERSION ==========")
        print(f"Input annotation: {args.annotation_path}")
        print(f"Output file: {args.output_path}")
        print(f"Image ID: {converted['image_id']}")
        print(f"Original objects: {converted['conversion_summary']['total_original_objects']}")
        print(f"Converted objects: {converted['conversion_summary']['converted_objects']}")
        print(f"Skipped objects: {converted['conversion_summary']['skipped_objects']}")

        if converted["objects"]:
            print("\nSample converted object:")
            print(json.dumps(converted["objects"][0], indent=2))
        else:
            print("\nNote: This annotation file contains no objects.")

        print("\nConversion complete.")

    elif args.labels_dir and args.output_dir:
        summary = convert_folder(args.labels_dir, args.output_dir)

        print("\n========== TASK 2: FOLDER CONVERSION ==========")
        print(f"Files converted: {summary['files_converted']}")
        print(f"Objects converted: {summary['objects_converted']}")
        print(f"Objects skipped: {summary['objects_skipped']}")
        print(f"Output directory: {summary['output_dir']}")
        print("\nFolder conversion complete.")

    else:
        print("ERROR: Please provide either:")
        print("1. --annotation_path and --output_path")
        print("OR")
        print("2. --labels_dir and --output_dir")


if __name__ == "__main__":
    main()
