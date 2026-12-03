sep = "\n"


def fn():
  pass


# ---


def part1(trees):
  cnt = 0

  max_size = len(trees)
  for size in range(1, max_size):
    for x in range(0, max_size - size):
      for y in range(0, max_size - size):
        if (
          trees[x][y] and
          trees[x + size][y] and
          trees[x][y + size] and
          trees[x + size][y + size]
        ):
          # print(size, x, y)
          cnt += 1
  
  return cnt


def part2(trees):
  cnt = 0

  max_size = len(trees)
  for size in range(1, max_size):
    for y in range(0, max_size):
      for x in range(0, max_size):
        for rot in range(-size + 1, size + 1):
          if x + rot < 0 or y - rot < 0:
            continue
          try:
            if (
              trees[y][x] and
              trees[y + size][x + rot] and
              trees[y - rot][x + size] and
              trees[y + size - rot][x + size + rot]
            ):
              # print(x, y, size, rot)
              cnt += 1
          except:
            pass

  return cnt


if __name__ == "__main__":
  a = []

  with open("in.txt", "r") as file:
    lines = file.read().split(sep)

    for line in lines:
      a.append([c == "#" for c in line])

  sol1 = part1(a)
  print("part 1:", sol1)

  sol2 = part2(a)
  print("part 2:", sol2)
