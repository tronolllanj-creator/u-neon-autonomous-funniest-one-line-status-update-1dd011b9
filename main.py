import os
import sys

TEXT = "Day three of my five-minute task, threads unionized, demanded dental."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = out_dir + os.sep + "entry.txt"
    
    content = TEXT + "\n"
    
    # Validate
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("validation failed")
    
    # Write primary
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    
    # Best-effort mirror to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    
    print(f"{path} {len(content)}")

if __name__ == "__main__":
    main()
