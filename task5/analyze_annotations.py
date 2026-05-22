from pathlib import Path
import argparse
import json
import csv
from collections import Counter

import matplotlib.pyplot as plt


def analyze_annotations(labels_dir: Path):
    """
    Analyze xBD/xView2 annotation JSON files.

    Computes:
    - class distribution
    - damage class distribution
    - number of annotations per image
    - empty annotation files
    """

    json_files = sorted(labels_dir.glob("*.json"))

    class_counter = Counter()
    damage_counter = Counter()
    annotations_per_image = {}
    empty_files = []
    read_errors = []

    total_annotations = 0

    for json_file in json_files:
        try:
            with json_file.open("r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as error:
            read_errors.append({"file": json_file.name, "error": str(error)})
            continue

        xy_features = data.get("features", {}).get("xy", [])
        annotation_count = len(xy_features)

        annotations_per_image[json_file.stem] = annotation_count
        total_annotations += annotation_count

        if annotation_count == 0:
            empty_files.append(json_file.name)

        for obj in xy_features:
            properties = obj.get("properties", {})

            object_class = properties.get("feature_type", "unknown")
            damage_class = properties.get("subtype", "no_damage_label")

            class_counter[object_class] += 1
            damage_counter[damage_class] += 1

    number_of_files = len(json_files)
    non_empty_files = number_of_files - len(empty_files)

    counts = list(annotations_per_image.values())

    if counts:
        min_annotations = min(counts)
        max_annotations = max(counts)
        avg_annotations = sum(counts) / len(counts)
    else:
        min_annotations = 0
        max_annotations = 0
        avg_annotations = 0

    non_empty_counts = [count for count in counts if count > 0]

    if non_empty_counts:
        avg_annotations_non_empty = sum(non_empty_counts) / len(non_empty_counts)
    else:
        avg_annotations_non_empty = 0

    summary = {
        "dataset_summary": {
            "annotation_files": number_of_files,
            "read_errors": len(read_errors),
            "total_annotations": total_annotations,
            "non_empty_annotation_files": non_empty_files,
            "empty_annotation_files": len(empty_files),
            "min_annotations_per_image": min_annotations,
            "max_annotations_per_image": max_annotations,
            "average_annotations_per_image": round(avg_annotations, 2),
            "average_annotations_per_non_empty_image": round(avg_annotations_non_empty, 2),
        },
        "class_distribution": dict(class_counter),
        "damage_class_distribution": dict(damage_counter),
        "read_errors": read_errors,
    }

    return summary, annotations_per_image, empty_files


def save_json(data, output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def save_annotations_per_image_csv(annotations_per_image, output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["image_id", "annotation_count"])

        for image_id, count in sorted(annotations_per_image.items()):
            writer.writerow([image_id, count])


def plot_bar_chart(counter_dict, title, xlabel, ylabel, output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)

    labels = list(counter_dict.keys())
    values = list(counter_dict.values())

    plt.figure(figsize=(10, 6))
    plt.bar(labels, values)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()


def plot_annotations_per_image_histogram(annotations_per_image, output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)

    counts = list(annotations_per_image.values())

    plt.figure(figsize=(10, 6))
    plt.hist(counts, bins=50)
    plt.title("Annotations per Image Distribution")
    plt.xlabel("Number of annotations per image")
    plt.ylabel("Number of images")
    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close()


def write_summary_markdown(summary, output_path: Path):
    dataset = summary["dataset_summary"]
    class_distribution = summary["class_distribution"]
    damage_distribution = summary["damage_class_distribution"]

    dominant_class = max(class_distribution, key=class_distribution.get) if class_distribution else "N/A"
    dominant_damage = max(damage_distribution, key=damage_distribution.get) if damage_distribution else "N/A"

    text = f"""# Task 5: Data Analysis & Insights Summary

## Overview

This analysis was performed on the xBD/xView2 annotation JSON files. The goal was to compute basic annotation statistics, including class distribution and the number of annotations per image.

## Dataset Summary

- Annotation files analyzed: {dataset["annotation_files"]}
- Total annotations: {dataset["total_annotations"]}
- Non-empty annotation files: {dataset["non_empty_annotation_files"]}
- Empty annotation files: {dataset["empty_annotation_files"]}
- Minimum annotations per image: {dataset["min_annotations_per_image"]}
- Maximum annotations per image: {dataset["max_annotations_per_image"]}
- Average annotations per image: {dataset["average_annotations_per_image"]}
- Average annotations per non-empty image: {dataset["average_annotations_per_non_empty_image"]}
- Read errors: {dataset["read_errors"]}

## Class Distribution

The main annotated object class is `{dominant_class}`.

Class distribution:

"""

    for class_name, count in class_distribution.items():
        text += f"- {class_name}: {count}\n"

    text += "\n## Damage Class Distribution\n\n"

    for damage_class, count in damage_distribution.items():
        text += f"- {damage_class}: {count}\n"

    text += f"""

## Key Observations

- The dataset mainly contains building annotations, which matches the xBD/xView2 disaster damage assessment task.
- There is a clear imbalance in the damage labels. The most frequent damage category is `{dominant_damage}`.
- Some annotation files contain no building objects, which explains the presence of empty annotation files.
- The number of annotations varies across images, meaning some satellite tiles contain many buildings while others contain few or none.
- This imbalance should be considered during future model training, sampling, or statistical analysis.

## Notes

The class distribution is mostly focused on object type, while the damage distribution gives more useful insight for disaster assessment. Since xBD mainly annotates buildings, damage class imbalance is more informative than object class imbalance.
"""

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Analyze xBD/xView2 annotation dataset.")
    parser.add_argument(
        "--labels_dir",
        type=str,
        required=True,
        help="Path to the annotation labels folder, e.g. train/labels",
    )
    parser.add_argument(
        "--output_dir",
        type=str,
        default="outputs",
        help="Directory where analysis outputs will be saved.",
    )

    args = parser.parse_args()

    labels_dir = Path(args.labels_dir)
    output_dir = Path(args.output_dir)

    if not labels_dir.exists():
        raise FileNotFoundError(f"Labels directory not found: {labels_dir}")

    summary, annotations_per_image, empty_files = analyze_annotations(labels_dir)

    save_json(summary, output_dir / "annotation_analysis_summary.json")
    save_json(empty_files, output_dir / "empty_annotation_files.json")
    save_annotations_per_image_csv(
        annotations_per_image,
        output_dir / "annotations_per_image.csv",
    )

    plot_bar_chart(
        summary["class_distribution"],
        title="Class Distribution",
        xlabel="Class",
        ylabel="Number of annotations",
        output_path=output_dir / "class_distribution.png",
    )

    plot_bar_chart(
        summary["damage_class_distribution"],
        title="Damage Class Distribution",
        xlabel="Damage class",
        ylabel="Number of annotations",
        output_path=output_dir / "damage_class_distribution.png",
    )

    plot_annotations_per_image_histogram(
        annotations_per_image,
        output_dir / "annotations_per_image_histogram.png",
    )

    write_summary_markdown(summary, output_dir / "analysis_summary.md")

    print("Analysis completed successfully.")
    print(json.dumps(summary["dataset_summary"], indent=2))
    print("\nClass distribution:")
    print(json.dumps(summary["class_distribution"], indent=2))
    print("\nDamage class distribution:")
    print(json.dumps(summary["damage_class_distribution"], indent=2))
    print(f"\nOutputs saved to: {output_dir}")


if __name__ == "__main__":
    main()
