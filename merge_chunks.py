
import os

CHUNK_DIR = "phi-2-4bit"
OUTPUT = "model.safetensors"

parts = sorted([p for p in os.listdir(CHUNK_DIR) if p.startswith("model.part")])

with open(OUTPUT, "wb") as outfile:
    for part in parts:
        with open(os.path.join(CHUNK_DIR, part), "rb") as infile:
            outfile.write(infile.read())
        print("🔗 Merged:", part)

print("🎉 Rebuilt file saved as", OUTPUT)
