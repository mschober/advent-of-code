from shared.io_handling import get_input
from pathlib import Path

def fetch_day_input(day):
    project_dir = Path(__file__).parent.parent / "day_{day}".format(day=day)
    INPUT_FILE = project_dir / "input.txt"
    URL = "https://adventofcode.com/2026/day/{day}/input".format(day=day)
    return get_input(INPUT_FILE, URL)