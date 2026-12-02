sep = "\n"

CURR = 0

def get_next_chr():
  global CURR
  CURR += 1
  next_chr = "roygbv"[CURR % 6]

  # print(next_chr)

  return next_chr


def fn():
  pass


# ---


def part1(seq):
  total = 0

  for x in seq:
    while get_next_chr() != x:
      total += 1
    total += 1
    # print(total)
  
  return total


def part2(seq):
  global CURR
  CURR = 0

  options = "rvbgyo"
  d = {o: options.index(o) for o in options}

  reordered = sorted(seq, key=lambda x: d.get(x, 6))
  reordered_str = "".join(reordered)

  # print(reordered_str)

  sol = part1(reordered_str)

  return sol


if __name__ == "__main__":
  a = []

  with open("input02.txt", "r") as file:
    line = file.read().split(sep)

  sol1 = part1(line[0])
  print("part 1:", sol1)

  sol2 = part2(line[0])
  print("part 2:", sol2)
