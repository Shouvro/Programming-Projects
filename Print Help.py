import os
import sys
import time

GREEN  = "\033[38;2;145;175;155m"  # Soft sage green
YELLOW = "\033[38;2;195;180;145m"  # Muted beige
RED    = "\033[38;2;190;130;130m"  # Soft red
CYAN   = "\033[38;2;215;220;225m"  # Off-white
RESET  = "\033[0m"
os.system("cls" if os.name == "nt" else "clear")

if os.name == "nt":
    os.system("")


def type_text(text, delay=0.008, color=GREEN):
    sys.stdout.write(color)

    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)

    print(RESET)


def loading():
    for i in range(41):
        percent = int(i / 40 * 100)
        bar = "#" * i + "-" * (40 - i)

        sys.stdout.write(
            f"\r{GREEN}[{bar}] {percent:3d}%{RESET}"
        )
        sys.stdout.flush()
        time.sleep(0.04)

    print("\n")


def line():
    print(GREEN + "-" * 55 + RESET)


print(GREEN + r"""
    ____  __  ______  __    _______  __
   / __ \/ / / / __ \/ /   / ____/ |/ /
  / / / / / / / /_/ / /   / __/  |   /
 / /_/ / /_/ / ____/ /___/ /___ /   |
/_____/\____/_/   /_____/_____//_/|_|

       M A N U A L   P R I N T   S Y S T E M
                  VERSION 2.0
""" + RESET)

line()

type_text("[SYS] Initializing print engine...")
time.sleep(0.3)

type_text("[ OK ] Print engine initialized")
type_text("[ OK ] Duplex algorithm loaded")
type_text("[ OK ] System ready")

line()

try:
    start = int(input(
        GREEN + "\nroot@duplex:~$ start_page: " + RESET
    ))

    end = int(input(
        GREEN + "root@duplex:~$ end_page:   " + RESET
    ))

    if start < 1 or end < start:
        type_text("[ERROR] Invalid page range!", color=RED)

    else:
        total = end - start + 1
        sheets = (total + 1) // 2
        paired_end = end - (total % 2)

        first = list(range(start + 1, paired_end + 1, 2))[::-1]
        second = list(range(start, paired_end + 1, 2))

        print()
        type_text("[SYS] Analyzing page range...")
        type_text("[SYS] Calculating paper requirements...")
        type_text("[SYS] Generating print sequence...")

        loading()

        type_text("[ OK ] Sequence generated successfully")

        print()
        line()
        print(CYAN + "                  PRINT DATA" + RESET)
        line()

        print(GREEN + f"""
  PAGE RANGE       : {start} - {end}
  TOTAL PAGES      : {total}
  REQUIRED SHEETS  : {sheets}
  DUPLEX SHEETS    : {total // 2}
  SINGLE SHEETS    : {total % 2}
""" + RESET)

        if first:
            line()
            type_text("[01] FIRST PASS // REVERSE ORDER")

            print(CYAN + "\n" +
                  ",".join(map(str, first)) +
                  RESET + "\n")

            line()
            type_text(
                "[!!] FLIP AND REINSERT PAPER STACK",
                color=YELLOW
            )
            line()

            type_text("[02] SECOND PASS // NORMAL ORDER")

            print(CYAN + "\n" +
                  ",".join(map(str, second)) +
                  RESET + "\n")

        if total % 2 != 0:
            line()
            type_text(
                "[03] SEPARATE PAGE DETECTED",
                color=YELLOW
            )
            print(YELLOW + f"\n  PRINT SEPARATELY: {end}\n" + RESET)

        line()
        type_text("[ OK ] All operations completed.")
        type_text("[ OK ] Printing plan ready.")
        line()

except ValueError:
    type_text("[ERROR] Invalid numeric input!", color=RED)

input(GREEN + "\nroot@duplex:~$ Press Enter to exit..." + RESET)