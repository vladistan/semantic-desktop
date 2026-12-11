"""Fail when a slot_usage entry carries a description.

A slot has one description on its top-level slot. Class-specific meaning belongs in the class
description, or in a differently named slot.
"""

import sys

import yaml


def usage_descriptions(schema):
    found = []
    for class_name, cls in (schema.get("classes") or {}).items():
        for slot_name, usage in ((cls or {}).get("slot_usage") or {}).items():
            if isinstance(usage, dict) and usage.get("description"):
                found.append(f"{class_name}.{slot_name}")
    return found


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as handle:
        found = usage_descriptions(yaml.safe_load(handle))
    print(f"slot_usage descriptions={len(found)}")
    for entry in found:
        print("  " + entry)
    sys.exit(1 if found else 0)
