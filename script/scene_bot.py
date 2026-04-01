import json
import random
from pathlib import Path

SCENES_FILE = Path(r"E:\scenebot\databae\shakespeare_scenes.json")
SUMMARIES_FILE = Path(r"E:\scenebot\databae\shakespeare_summaries.json")


def load_json(path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def make_key(play, act, scene):
    return f"{play}|{act}|{scene}"


def build_summary_lookup(summaries):
    lookup = {}
    for item in summaries:
        key = make_key(item["play"], item["act"], item["scene"])
        lookup[key] = item
    return lookup


def main():
    scenes = load_json(SCENES_FILE)
    summaries = load_json(SUMMARIES_FILE)
    summary_lookup = build_summary_lookup(summaries)

    scene = random.choice(scenes)
    key = make_key(scene["play"], scene["act"], scene["scene"])
    summary_data = summary_lookup.get(key)

    print("=" * 80)
    print(f"{scene['play']} — Act {scene['act']}, Scene {scene['scene']}")
    print("=" * 80)
    print(scene["text"])

    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)

    if summary_data:
        print(summary_data["summary"])
        print("\nCONTEXT")
        print(summary_data["context"])
    else:
        print("No cached summary found for this scene.")


if __name__ == "__main__":
    main()