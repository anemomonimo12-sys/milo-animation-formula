"""Milo Animation Formula: writes the locked prompt formula for the
AI animation video "Milo the Orange Cat and the Rain Lantern" to
/output/entry.txt. Stdlib only; deterministic; no network, no reads
outside this repo."""

import os

ENTRY = (
    "MILO FORMULA \u2014 'Milo the Orange Cat and the Rain Lantern' | 90s, 16:9, 24fps.\n"
    "\n"
    "CHAR LOCK \u2014 paste verbatim in every prompt: 'Milo, small orange tabby cat, 30cm tall, "
    "round head, big amber eyes, white chest patch, dark-orange stripes on back and tail tip, short legs, "
    "soft cel-shaded fur.' Never change size, markings, eye colour.\n"
    "\n"
    "SOUND LOCK \u2014 every scene: rain -18dB, lantern hum 220Hz sine -24dB, piano A minor 72bpm, "
    "warm slow narrator. Rain and hum never stop.\n"
    "\n"
    "CHAIN: 1 Midjourney v6 stills, seed 42, --ar 16:9 --style raw, negative 'blurry, extra limbs, text'. "
    "2 Runway Gen-4 video, 5s clips, motion 5. 3 Topaz 2x upscale to 1080p. "
    "4 Resolve teal-orange grade, grain 10%. 5 QC: stripes must match frame 1.\n"
    "\n"
    "SCENES (CHAR LOCK + SOUND LOCK + shot): 1 Rainy street, wide, Milo under awning. "
    "2 Alley, low angle, puddle reflections. 3 Lantern found, close-up, glow warms fur. "
    "4 Glow, slow push-in, lantern lights street. 5 Home, Milo asleep by lantern, rain fades."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
