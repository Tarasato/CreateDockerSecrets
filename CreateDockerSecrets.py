import os

if not os.path.exists("secrets"):
    os.makedirs("secrets")

with open(".env") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "=" in line:
            key, value = line.split("=", 1)
            value = value.strip().strip('"').strip("'")
            with open(f"secrets/{key}.txt", "w") as out:
                out.write(value)
            print(f"✅ Created secrets/{key}.txt")
