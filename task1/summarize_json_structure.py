import json
from pathlib import Path
from collections import Counter, defaultdict

LABELS_DIR = Path("/mnt/c/Users/basha/Downloads/QCRI - WorkTerm - 2026/Probation Task - 2 Weeks/train_images_labels_targets/train/labels")

top_level_keys = Counter()
feature_keys = Counter()
metadata_keys = Counter()
object_keys = Counter()
property_keys = Counter()
feature_types = Counter()
subtypes = Counter()
wkt_prefixes = Counter()

total_files = 0
read_errors = 0
empty_xy_files = 0
non_empty_xy_files = 0
object_count_total = 0
sample_files = {}

for file in LABELS_DIR.glob("*.json"):
    total_files += 1

    try:
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

        for key in data.keys():
            top_level_keys[key] += 1

        features = data.get("features", {})
        for key in features.keys():
            feature_keys[key] += 1

        metadata = data.get("metadata", {})
        for key in metadata.keys():
            metadata_keys[key] += 1

        xy = features.get("xy", [])

        if len(xy) == 0:
            empty_xy_files += 1
            sample_files.setdefault("empty_xy", str(file))
        else:
            non_empty_xy_files += 1
            sample_files.setdefault("non_empty_xy", str(file))

        object_count_total += len(xy)

        for obj in xy:
            for key in obj.keys():
                object_keys[key] += 1

            wkt = obj.get("wkt")
            if isinstance(wkt, str):
                wkt_prefixes[wkt.split(" ")[0]] += 1

            props = obj.get("properties", {})
            for key in props.keys():
                property_keys[key] += 1

            if "feature_type" in props:
                feature_types[props["feature_type"]] += 1

            if "subtype" in props:
                subtypes[props["subtype"]] += 1

    except Exception:
        read_errors += 1
        sample_files.setdefault("read_error", str(file))

print("\n===== JSON STRUCTURE SUMMARY =====")
print("Total JSON files:", total_files)
print("Read errors:", read_errors)
print("Files with annotations:", non_empty_xy_files)
print("Files with empty xy:", empty_xy_files)
print("Total xy objects:", object_count_total)
print("Average objects per file:", round(object_count_total / total_files, 2) if total_files else 0)

print("\nTop-level keys:")
print(dict(top_level_keys))

print("\nFeature keys:")
print(dict(feature_keys))

print("\nMetadata keys:")
print(dict(metadata_keys))

print("\nObject keys inside features.xy:")
print(dict(object_keys))

print("\nProperty keys inside objects:")
print(dict(property_keys))

print("\nWKT geometry types:")
print(dict(wkt_prefixes))

print("\nFeature types:")
print(dict(feature_types))

print("\nDamage subtypes:")
print(dict(subtypes))

print("\nSample files:")
print(sample_files)
