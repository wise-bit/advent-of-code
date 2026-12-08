sep = "\n"


def expand_seed(s, l):
  p = 0
  while len(s) < l:
    s += s[p:2*p+1][::-1]
    p += 1
  return s


# TODO: add writeup for this very cool math
def get_character_at_n(s, i):
  l = len(s)
  while i >= l:
    p = int((8*(i-l)+1)**0.5 - 1)//2
    q = l + p*(p+1)//2
    i = 2*p - (i-q)
  return s[i]


# ---


def part1(seed, start, length):
  # print(seed, start, length)
  expanded = expand_seed(seed, start + length)

  sol = expanded[start : start + length]
  return sol


def part2(seed, start, length):
  start += 100000000000000
  chars = [get_character_at_n(seed, i) for i in range(start, start+length)]

  sol = "".join(chars)
  return sol


if __name__ == "__main__":
  with open("in.txt", "r") as file:
    lines = file.read().split(sep)
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1]) - 1
    length = int(lines[2].split(": ")[1])


  sol1 = part1(seed, start, length)
  print("part 1:", sol1)

  sol2 = part2(seed, start, length)
  print("part 2:", sol2)
