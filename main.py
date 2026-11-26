# Funniest Time Machine Warning Label — entry for make.fun.
# Writes the warning label line to entry.txt in the output directory.
import os

LINE = "WARNING: your past self will ask for the Wi-Fi password. Do not answer — he will only waste it on videos."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
