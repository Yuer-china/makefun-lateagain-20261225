line = "Sorry I'm late - I was early until my brain remembered my keys, charger, and umbrella in three rooms, turning leaving into a scavenger hunt."
try:
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except Exception:
    pass
print(line)
