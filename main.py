import os

ENTRY = "Dear Owner, please accept my resignation, effective today. After 4,127 snoozes, I can no longer in good conscience wake someone who refuses to wake. My replacement starts Monday."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")

if __name__ == "__main__":
    main()
