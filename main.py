import os

ENTRY = (
    "Bitcoin daily close on 7 December: $44,350. "
    "The bounce off the twice-tested $42,877 low carries into the session as shorts cover, "
    "but the recovery stalls just under the $44,493 shelf, "
    "the last consolidation level before the crash."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
print(f"characters: {len(ENTRY)}")
