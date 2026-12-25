import os

ENTRY = (
    "At 06:00 my tidy routine flagged the last mince pie as unattended "
    "property. The theft report I filed names me; Grandma will pass "
    "sentence at breakfast."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
