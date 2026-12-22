import itertools

COLORS = [
    "\033[31m",  # red
    "\033[33m",  # yellow
    "\033[32m",  # green
    "\033[36m",  # cyan
    "\033[34m",  # blue
    "\033[35m",  # magenta
]
RESET = "\033[0m"


def rainbow_text(text: str) -> str:
    palette = itertools.cycle(COLORS)
    return "".join(
        ch if ch.isspace() else f"{next(palette)}{ch}{RESET}"
        for ch in text
    )


print(rainbow_text("Hello, rainbow world!"))
