import argparse
from pathlib import Path


ENTRY = "My Monday peaked when the bus driver waited for me. We both got to watch me run for the wrong bus."


def main():
    parser = argparse.ArgumentParser(description="Write the one-line Monday review.")
    parser.add_argument("destination", nargs="?", type=Path, default="/output/entry.txt")
    destination = parser.parse_args().destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
