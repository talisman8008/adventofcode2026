import sys

def parse(text):
    return text.strip()

def part1(program):
    waypoints = "roygbv"
    currpos = 0
    i= 0
    totdis=0
    while i < len(program):
        if waypoints[currpos % 6] == program[i]:
            currpos += 6
            totdis += 6
        while waypoints[currpos % 6] != program[i]:
            currpos += 1
            totdis += 1
        i += 1
    return totdis

def part2(data):
    return None

if __name__ == "__main__":
    day = __file__.split("/")[-1].replace(".py", "")
    kind = sys.argv[1] if len(sys.argv) > 1 else "input"   # "example" or "input"
    with open(f"{day}_{kind}.txt") as f:
        data = parse(f.read())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))