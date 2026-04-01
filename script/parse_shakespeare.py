import json
import re
from pathlib import Path

INPUT_FILE = Path(r"E:\scenebot\databae\shakespeare_complete.txt")
OUTPUT_FILE = Path(r"E:\scenebot\databae\shakespeare_scenes.json")
VALID_PLAYS = {
    "ALL’S WELL THAT ENDS WELL",
    "THE TRAGEDY OF ANTONY AND CLEOPATRA",
    "AS YOU LIKE IT",
    "THE COMEDY OF ERRORS",
    "THE TRAGEDY OF CORIOLANUS",
    "CYMBELINE",
    "THE TRAGEDY OF HAMLET, PRINCE OF DENMARK",
    "THE TRAGEDY OF JULIUS CAESAR",
    "THE FIRST PART OF KING HENRY THE FOURTH",
    "THE SECOND PART OF KING HENRY THE FOURTH",
    "THE LIFE OF KING HENRY THE FIFTH",
    "THE FIRST PART OF HENRY THE SIXTH",
    "THE SECOND PART OF KING HENRY THE SIXTH",
    "THE THIRD PART OF KING HENRY THE SIXTH",
    "KING HENRY THE EIGHTH",
    "THE LIFE AND DEATH OF KING JOHN",
    "THE TRAGEDY OF KING LEAR",
    "LOVE’S LABOUR’S LOST",
    "THE TRAGEDY OF MACBETH",
    "MEASURE FOR MEASURE",
    "THE MERCHANT OF VENICE",
    "THE MERRY WIVES OF WINDSOR",
    "A MIDSUMMER NIGHT’S DREAM",
    "MUCH ADO ABOUT NOTHING",
    "THE TRAGEDY OF OTHELLO, THE MOOR OF VENICE",
    "PERICLES, PRINCE OF TYRE",
    "KING RICHARD THE SECOND",
    "KING RICHARD THE THIRD",
    "THE TRAGEDY OF ROMEO AND JULIET",
    "THE TAMING OF THE SHREW",
    "THE TEMPEST",
    "THE LIFE OF TIMON OF ATHENS",
    "THE TRAGEDY OF TITUS ANDRONICUS",
    "TROILUS AND CRESSIDA",
    "TWELFTH NIGHT; OR, WHAT YOU WILL",
    "THE TWO GENTLEMEN OF VERONA",
    "THE TWO NOBLE KINSMEN",
    "THE WINTER’S TALE",
}
def main():
    text = INPUT_FILE.read_text(encoding="utf-8")

    # strip gutenberg header/footer
    start = text.find("*** START")
    end = text.find("*** END")
    text = text[start:end]

    lines = text.splitlines()

    scenes = []
    current_play = None
    current_act = None
    current_scene = None
    buffer = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        # detect play titles
        if line in VALID_PLAYS:
            if current_scene and buffer:
                scenes.append({
                    "play": current_play,
                    "act": current_act,
                    "scene": current_scene,
                    "text": "\n".join(buffer).strip()
                })
                buffer = []

            current_play = line
            current_act = None
            current_scene = None
            continue

        # detect act
        act_match = re.match(r"ACT ([IVX]+)", line)
        if act_match:
            # save previous scene before switching acts
            if current_scene and buffer:
                scenes.append({
                    "play": current_play,
                    "act": current_act,
                    "scene": current_scene,
                    "text": "\n".join(buffer).strip()
                })
                buffer = []

            current_act = act_match.group(1)
            current_scene = None
            continue

        # detect scene
        scene_match = re.match(r"SCENE ([IVX]+)", line)
        if scene_match and current_act:
            # save previous scene before switching scenes
            if current_scene and buffer:
                scenes.append({
                    "play": current_play,
                    "act": current_act,
                    "scene": current_scene,
                    "text": "\n".join(buffer).strip()
                })
                buffer = []

            current_scene = scene_match.group(1)
            continue

        # collect scene text
        if current_scene:
            buffer.append(line)

    # save last scene
    if current_scene and buffer:
        scenes.append({
            "play": current_play,
            "act": current_act,
            "scene": current_scene,
            "text": "\n".join(buffer).strip()
        })

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        json.dump(scenes, f, indent=2)

    print(f"Created {len(scenes)} scenes.")

if __name__ == "__main__":
    main()