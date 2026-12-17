import os

ENTRY = "'Play hard to get,' my sister advised; I ignored my crush so convincingly she married my best friend \u2014 I'm now godfather to their kid."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
