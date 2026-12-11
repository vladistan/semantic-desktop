"""Dump or compare the induced slots of every class; descriptions are ignored."""

import json
import os
import sys

from linkml_runtime import SchemaView

FIELDS = (
    "range",
    "required",
    "recommended",
    "multivalued",
    "identifier",
    "key",
    "inlined",
    "inlined_as_list",
    "pattern",
    "minimum_value",
    "maximum_value",
    "slot_uri",
    "ifabsent",
    "designates_type",
    "any_of",
    "exactly_one_of",
)


def plain(value):
    if value is None or isinstance(value, bool | int | float | str):
        return value
    if isinstance(value, list):
        return [plain(item) for item in value]
    return str(value)


def snapshot(schema_path):
    view = SchemaView(schema_path)
    result = {}
    for class_name in sorted(view.all_classes()):
        slots = {}
        for slot in view.class_induced_slots(class_name):
            entry = {field: plain(getattr(slot, field, None)) for field in FIELDS}
            annotations = slot.annotations._items() if slot.annotations else []
            entry["annotations"] = {
                key: plain(getattr(ann, "value", ann)) for key, ann in annotations
            }
            slots[slot.name] = entry
        result[class_name] = slots
    return result


def compare(before, after):
    problems = []
    for class_name in sorted(set(before) | set(after)):
        old, new = before.get(class_name), after.get(class_name)
        if old is None or new is None:
            problems.append(
                f"{class_name}: class {'added' if old is None else 'removed'}"
            )
            continue
        for slot_name in sorted(set(old) | set(new)):
            if slot_name not in new:
                problems.append(f"{class_name}.{slot_name}: slot removed")
            elif slot_name not in old:
                problems.append(f"{class_name}.{slot_name}: slot added")
            else:
                for field in sorted(set(old[slot_name]) | set(new[slot_name])):
                    if old[slot_name].get(field) != new[slot_name].get(field):
                        problems.append(
                            f"{class_name}.{slot_name}.{field}: "
                            f"{old[slot_name].get(field)!r} -> {new[slot_name].get(field)!r}"
                        )
    return problems


if __name__ == "__main__":
    mode, schema, target = sys.argv[1], sys.argv[2], sys.argv[3]
    if mode == "dump":
        with open(target, "w", encoding="utf-8") as handle:
            json.dump(snapshot(schema), handle, indent=1, sort_keys=True)
        print(f"wrote {target}")
    elif mode == "compare":
        if not os.path.exists(target):
            print(f"no baseline at {target}; run: just slots-baseline")
            sys.exit(2)
        with open(target, encoding="utf-8") as handle:
            baseline = json.load(handle)
        issues = compare(baseline, json.loads(json.dumps(snapshot(schema))))
        print("\n".join(issues) if issues else "identical")
        sys.exit(1 if issues else 0)
