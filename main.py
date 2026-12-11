"""Write the one-line excuse entry to the output file."""

import os


def entry_line():
    return "Sorry I'm late — I passed my driving test at 8:40, and Mr. Osei, who failed me eleven times, insisted on riding home in the back seat."


def write_entry(line):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


def main():
    line = entry_line()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
