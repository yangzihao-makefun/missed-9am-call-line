import os

# Missed the 9 AM Call entry.
# Believable first, funny second: a laptop update and
# a dead phone are ordinary, and the sting is the
# brief demotion to a person from 1997, unreachable
# and faintly proud of it. No alarm, no traffic.
# Revision: "briefly" keeps it believable -- the
# excuse ends, the apology does not drag.
LINE = (
    "Sorry I missed the 9 AM call \u2014 my laptop updated, "
    "my phone died, and I briefly became a person from 1997."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
