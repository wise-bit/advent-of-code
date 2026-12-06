sep = "\n"


def dist_to_edge(m: dict, x, prev: int = -1) -> int:  # type: ignore
  # print(x)
  if len(m[x]) == 3:
    return 0
  elif len(m[x]) == 2:
    return -1  # corner, dont care

  if prev == -1:
    return 1 + min(dist_to_edge(m, i, x) for i in m[x])
  for i in m[x]:
    if i != prev and set(m[prev]) & set(m[i]) == {x}:
      return 1 + dist_to_edge(m, i, x)


def dist_between(m: dict, x: int, y: int):
  curr = [x]
  seen = {x}
  dist = 0
  while curr:
    if y in curr:
      return dist
    next_nodes = []
    for node in curr:
      for n in m[node]:
        if n not in seen:
          seen.add(n)
          next_nodes.append(n)
    curr = next_nodes
    dist += 1
  return -1


def graph_to_grid(m: dict, size: int, top_left: int, top_right: int, bottom_left: int):
  arr = [[-1 for _ in range(size)] for _ in range(size)]
  arr[0][0] = top_left
  arr[0][-1] = top_right
  arr[-1][0] = bottom_left

  placed = {top_left}

  for x in range(0, size):
    for y in range(0, size - 1):
      curr = arr[y][x]
      options = [x for x in m[curr] if x not in placed]
      # print(curr, options, x, y, size-1)

      if x == size - 1:
        if y == size - 1:
          continue
        bottom = options[0]
        right = -1  # will not matter
      else:
        a, b = options  # should only have 2
        bottom = a if dist_between(m, a, bottom_left) < dist_between(m, b, bottom_left) else b
        right = b if bottom == a else a

      arr[y+1][x] = bottom
      placed.add(bottom)
      if y == 0 and x != size - 1:
        arr[y][x+1] = right
        placed.add(right)

      # print_grid(arr)
      # print()

  return arr


def print_grid(arr: list[list[int]]):
  for l in arr:
    print(" ".join(str(x).zfill(2) for x in l))


def find_n(arr: list[list[int]], n: int, x_shift: int = 0, y_shift: int = 0) -> list[tuple[int, int]]:
  matches = [
    (y + y_shift, x + x_shift)
    for y, row in enumerate(arr)
    for x, val in enumerate(row)
    if val == n
  ]

  return matches


# ---


def part1(m):
  # print(m)
  # print(dist_to_edge(m, 6))

  highest_score = -1
  best_match = -1

  for x in m:
    curr = dist_to_edge(m, x)
    if curr > highest_score:
      highest_score = curr
      best_match = x
  
  return best_match


def part2(m):
  # exploration
  # corners = [x for x in m if len(m[x]) == 2]  # [734, 1271, 1679, 71]
  # print(corners)
  # print(dist_to_edge(m, 1))                   # 4: 47,30
  # print(dist_to_edge(m, 2))                   # 7: 29,59
  # print(dist_to_edge(m, 3))                   # 4: 56,35
  # print(dist_to_edge(m, 1594))                # 20: ??,??
  # print(dist_between(m, 734, 1271))    # 80: opposites
  # print(dist_between(m, 734, 1679))    # 40: adjacent
  # print(dist_between(m, 734, 71))      # 40: adjacent

  corners = [x for x in m if len(m[x]) == 2]
  # NOTE: try all options
  corners.insert(0, corners.pop())
  corners.insert(0, corners.pop())
  corners.insert(0, corners.pop())

  top_left = corners[0]

  min_dist = min(dist_between(m, top_left, corners[1]), dist_between(m, top_left, corners[2]))
  adjacent_corners = [c for c in corners if dist_between(m, top_left, c) == min_dist]

  # NOTE: try both combos
  top_right = adjacent_corners[1]
  bottom_left = adjacent_corners[0]
  
  size = int(len(m)**0.5)
  arr = graph_to_grid(m, size, top_left, top_right, bottom_left)

  # added_arr = [[x + 21 for x in ar] for ar in arr]

  x_shift = 26
  y_shift = 20
  # print(find_n(arr, 1, x_shift, y_shift))
  # print(find_n(arr, 2, x_shift, y_shift))
  # print(find_n(arr, 3, x_shift, y_shift))

  # print_grid(arr)

  sol = ",".join(list(map(str, find_n(arr, 2026, x_shift, y_shift)[0])))
  return sol


if __name__ == "__main__":
  a = []

  # test_s = set()

  with open("in.txt", "r") as file:
    lines = file.read().split(sep)

    for line in lines:
      parts = line.split("-")
      _a = int(parts[0])
      _b = list(map(int, parts[1].split(",")))

      # test_s.add(_a)
      # for i in _b:
      #   test_s.add(i)

      a.append((_a, _b))

  # print(len(test_s))

  m = dict()
  for conn in a:
    l = conn[0]
    rs = conn[1]
    for r in rs:
      if l in m:
        m[l].add(r)
      else:
        m[l] = {r}
      if r in m:
        m[r].add(l)
      else:
        m[r] = {l}

  # sol1 = part1(m)
  # print("part 1:", sol1)

  sol2 = part2(m)
  print("part 2:", sol2)
