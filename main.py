"""Write a one-line excuse from a Wi-Fi router that dropped your call.

The router speaks in first person, deadpan, blaming a mundane household
appliance with genuine device logic: microwaves really do interfere with
2.4 GHz Wi-Fi. The punchline lands in the final words.
"""

import os

LINE = (
    "I dropped your call because the microwave was shouting over you "
    "in 2.4 GHz, and I refuse to referee another custody battle "
    "for the spectrum."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
