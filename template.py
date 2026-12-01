import sys

def parse(text):
    return text.strip().split("\n")

def part1(data):
    return None

def part2(data):
    return None

if __name__ == "__main__":
    day = __file__.split("/")[-1].replace(".py", "")
    kind = sys.argv[1] if len(sys.argv) > 1 else "input"   # "example" or "input"
    with open(f"{day}_{kind}.txt") as f:
        data = parse(f.read())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))