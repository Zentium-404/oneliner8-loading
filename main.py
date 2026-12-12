try:
    import os
except ImportError:
    raise SystemExit("The standard-library os module is required.")


TEXT = "Tip: Patience is loading. Staring at this bar has never once made it move, and yet here we are, both of us pretending you have somewhere to be.\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(temporary_path, "wb") as output:
        output.write(TEXT.encode("utf-8"))
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
