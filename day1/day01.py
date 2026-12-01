import sys
from collections import Counter
def parse(text):
    return [int(x) for x in text.strip().split("\n")]

def part1(data):
    cnt=Counter(data)
    corted=sorted(cnt.items(),key=lambda x:x[1],reverse=True)
    multi=corted[0][0]*corted[1][0]*corted[2][0]
    return multi

def part2(data):
    cnt=Counter(data)
    corted=sorted(cnt.items(),key=lambda x:x[1],reverse=True)
    s=len(corted)
    multi=corted[s-1][0]*corted[s-2][0]*corted[s-3][0]
    return multi

if __name__ == "__main__":
    day = __file__.split("/")[-1].replace(".py", "")
    kind = sys.argv[1] if len(sys.argv) > 1 else "input"   # "example" or "input"
    with open(f"{day}_{kind}.txt") as f:
        data = parse(f.read())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))