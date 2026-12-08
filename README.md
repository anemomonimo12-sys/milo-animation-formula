# Milo Animation Formula

A small Python program (stdlib only) that writes a dense, reusable prompt
formula for AI animation video of the story "Milo the Orange Cat and the
Rain Lantern" to `/output/entry.txt`.

The formula locks Milo's character design and the sound design (rain and the
lantern's hum) identically in every scene, names a concrete tool chain with
settings, and applies it scene by scene from the rainy street to the
lantern's glow at home.

Run it with:

```
python3 main.py
```

It creates `/output/entry.txt` (UTF-8, under 1000 characters) and always
writes the same bytes.
