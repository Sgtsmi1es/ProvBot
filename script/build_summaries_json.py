import json
import os
import time
from pathlib import Path

from openai import OpenAI

SCENES_FILE = Path(r"E:\scenebot\databae\shakespeare_scenes.json")
OUTPUT_FILE = Path(r"E:\scenebot\databae\shakespeare_summaries.json")
MODEL = "gpt-5.4"

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])


def load_scenes():
    with SCENES_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def load_existing():
    if OUTPUT_FILE.exists():
        with OUTPUT_FILE.open("r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save(data):
    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def make_key(scene):
    return f"{scene['play']}|{scene['act']}|{scene['scene']}"


def summarize(scene):
    prompt = f"""
You are helping a modern reader understand Shakespeare.

Play: {scene['play']}
Act: {scene['act']}
Scene: {scene['scene']}

Scene text:
{scene['text']}

Return exactly:

SUMMARY:
<3-5 sentence summary>

CONTEXT:
<2-4 sentence context in the play>
"""

    response = client.responses.create(
        model=MODEL,
        input=prompt
    )

    text = response.output_text.strip()

    summary = ""
    context = ""

    if "CONTEXT:" in text and "SUMMARY:" in text:
        after = text.split("SUMMARY:", 1)[1]
        summary_part, context_part = after.split("CONTEXT:", 1)
        summary = summary_part.strip()
        context = context_part.strip()
    else:
        summary = text

    return summary, context


def main():
    scenes = load_scenes()
    existing = load_existing()

    existing_keys = {
        f"{s['play']}|{s['act']}|{s['scene']}" for s in existing
    }

    total = len(scenes)

    for i, scene in enumerate(scenes, 1):
        key = make_key(scene)

        if key in existing_keys:
            print(f"[{i}/{total}] SKIP {key}")
            continue

        print(f"[{i}/{total}] RUN  {key}")

        try:
            summary, context = summarize(scene)

            existing.append({
                "play": scene["play"],
                "act": scene["act"],
                "scene": scene["scene"],
                "summary": summary,
                "context": context
            })

            save(existing)

            print(f"[{i}/{total}] DONE {key}")
            time.sleep(1)

        except Exception as e:
            print(f"[{i}/{total}] FAIL {key} -> {e}")
            time.sleep(3)

    print("Finished.")


if __name__ == "__main__":
    main()