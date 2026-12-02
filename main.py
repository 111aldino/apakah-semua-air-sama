import os

ENTRY_TEXT = "Tidak. H2O-nya sama, tapi air mata buat drama, air mineral buat gengsi, air keran buat yang sudah pasrah."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
