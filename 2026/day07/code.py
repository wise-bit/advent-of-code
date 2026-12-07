from matplotlib import pyplot as plt


sep = "\n"

# 1: "is at" (at), 2: "is" (last case), 3: "is between" (between)


def disp_plot(raw_coords):
  xs = [p[0] for p in raw_coords]
  ys = [p[1] for p in raw_coords]
  fig, ax = plt.subplots()
  sc = ax.scatter(xs, ys)
  txt = ax.text(0, 0, "")
  txt.set_visible(False)

  def hover(e):
    if e.inaxes == ax:
      ok, d = sc.contains(e)
      if ok:
        i = d["ind"][0]
        txt.set_position((xs[i], ys[i]))
        txt.set_text(f"{xs[i]}, {ys[i]}")
        txt.set_visible(True)
        fig.canvas.draw_idle()
        return
    txt.set_visible(False)
    fig.canvas.draw_idle()

  fig.canvas.mpl_connect("motion_notify_event", hover)

  plt.show()


# def make_grid_simple(coords):
#   # known, relative, betweens
#   grid = dict()

#   coords_known = [c for c in coords if c[0] == 1]
#   for c in coords_known:
#     grid[c[1]] = c[2]

#   # loop til done
#   coords_relative = [c for c in coords if c[0] == 2]
#   coords_betweens = [c for c in coords if c[0] == 3]

#   is_changed = True
#   while (coords_relative and coords_betweens) and "SHOVEL" not in grid and is_changed:
#     is_changed = False
#     coords_relative_unmapped = []
#     for c in coords_relative:
#       if c[2][0] in grid:
#         _ref = grid[c[2][0]]
#         grid[c[1]] = (_ref[0] + c[2][1][0], _ref[1] + c[2][1][1])
#         is_changed = True
#       else:
#         coords_relative_unmapped.append(c)

#     coords_betweens_unmapped = []
#     for c in coords_betweens:
#       if c[2][0] in grid and c[2][1] in grid:
#         _ref_1 = grid[c[2][0]]
#         _ref_2 = grid[c[2][1]]
#         grid[c[1]] = ((_ref_1[0] + _ref_2[0]) // 2, (_ref_1[1] + _ref_2[1]) // 2)
#         is_changed = True
#       else:
#         coords_betweens_unmapped.append(c)
    
#     coords_relative = coords_relative_unmapped
#     coords_betweens = coords_betweens_unmapped

#   print(len(grid), len(coords_relative) + len(coords_betweens))

#   return grid


def solve_relative(c, grid):
    a = c[1]
    b = c[2][0]
    dx, dy = c[2][1]
    if b in grid:
      bx, by = grid[b]
      grid[a] = (bx + dx, by + dy)
      return True
    elif a in grid:
      ax, ay = grid[a]
      grid[b] = (ax - dx, ay - dy)
      return True
    return False


def solve_between(c, grid):
  a = c[1]
  b, d = c[2]
  if b in grid and d in grid:
    bx, by = grid[b]
    dx, dy = grid[d]
    grid[a] = ((bx + dx) / 2, (by + dy) / 2)
    return True
  elif a in grid and b in grid:
    ax, ay = grid[a]
    bx, by = grid[b]
    grid[d] = (2 * ax - bx, 2 * ay - by)
    return True
  elif a in grid and d in grid:
    ax, ay = grid[a]
    dx, dy = grid[d]
    grid[b] = (2 * ax - dx, 2 * ay - dy)
    return True
  return False


def solve_combined(coords_relative, coords_betweens, grid):
  is_changed = False
  for r in coords_relative:
    a = r[1]
    b, (dx, dy) = r[2]
    if a in grid or b in grid:
      continue
    for c in coords_betweens:
      midpoint = c[1]
      p, q = c[2]
      if midpoint not in grid:
        continue
      if {a, b} == {p, q}:
        mx, my = grid[midpoint]
        grid[a] = (mx + dx / 2, my + dy / 2)
        grid[b] = (mx - dx / 2, my - dy / 2)
        is_changed = True
        break
  return is_changed


def gaussian(matrix, n):
  row = 0
  for col in range(n):
    for i in range(row, len(matrix)):
      if matrix[i][col] != 0:
        matrix[row], matrix[i] = matrix[i], matrix[row]
        break
    else:
      continue
    divisor = matrix[row][col]
    matrix[row] = [v / divisor for v in matrix[row]]
    for i in range(len(matrix)):
      if i != row:
        factor = matrix[i][col]
        matrix[i] = [
          a - factor * b
          for a, b in zip(matrix[i], matrix[row])
        ]
    row += 1
  return matrix


def solve_gaussian(coords_relative, coords_betweens, grid):
  unknowns = set()
  for c in coords_relative:
    unknowns.update([c[1], c[2][0]])
  for c in coords_betweens:
    unknowns.update([c[1], *c[2]])
  unknowns = list(unknowns - grid.keys())
  n = len(unknowns)

  matrix = []
  for c in coords_relative:
    a = c[1]
    b, (dx, dy) = c[2]
    row = [0] * n + [dx, dy]
    for name, coeff in [(a, 1), (b, -1)]:
      if name in grid:
        row[-2] -= coeff * grid[name][0]
        row[-1] -= coeff * grid[name][1]
      else:
        row[unknowns.index(name)] += coeff
    matrix.append(row)
  for c in coords_betweens:
    a = c[1]
    b, d = c[2]
    row = [0] * (n + 2)
    for name, coeff in [(a, 2), (b, -1), (d, -1)]:
      if name in grid:
        row[-2] -= coeff * grid[name][0]
        row[-1] -= coeff * grid[name][1]
      else:
        row[unknowns.index(name)] += coeff
    matrix.append(row)
  matrix = gaussian(matrix, n)
  is_changed = False
  for row in matrix:
    indexes = [i for i in range(n) if row[i] != 0]
    if len(indexes) == 1:
      i = indexes[0]
      grid[unknowns[i]] = (
        row[-2] / row[i],
        row[-1] / row[i]
      )
      is_changed = True
  return is_changed


def make_grid(coords):
  # known, relative, betweens
  grid = dict()

  coords_known = [c for c in coords if c[0] == 1]
  for c in coords_known:
    grid[c[1]] = c[2]

  # loop til done
  coords_relative = [c for c in coords if c[0] == 2]
  coords_betweens = [c for c in coords if c[0] == 3]

  is_changed = True
  while (coords_relative or coords_betweens) and is_changed:
    is_changed = False
    coords_relative_unmapped = []
    for c in coords_relative:
      do_solve = solve_relative(c, grid)
      if do_solve:
        is_changed = True
      else:
        coords_relative_unmapped.append(c)

    coords_betweens_unmapped = []
    for c in coords_betweens:
      do_solve = solve_between(c, grid)
      if do_solve:
        is_changed = True
      else:
        coords_betweens_unmapped.append(c)
    
    coords_relative = coords_relative_unmapped
    coords_betweens = coords_betweens_unmapped

    # if not is_changed:
      # do_solve = solve_combined(
      #     coords_relative,
      #     coords_betweens,
      #     grid
      # )
      # is_changed = do_solve
    
    if not is_changed:
      do_solve = solve_gaussian(
          coords_relative,
          coords_betweens,
          grid
      )
      is_changed = do_solve

  # print("Mapped points:", len(grid))
  # print("Unmapped relative:", len(coords_relative))
  # print("Unmapped between:", len(coords_betweens))

  # print("SHOVEL:", grid.get("SHOVEL"))
  # print("X:", grid.get("X"))

  return grid


# ---


def part1(coords):
  grid = make_grid(coords)
  # print(grid)

  sol = ",".join(list(map(str, map(int, grid["SHOVEL"]))))
  return sol


def part2(coords):
  grid = make_grid(coords)

  sol = ",".join(list(map(str, map(int, grid["X"]))))
  return sol


if __name__ == "__main__":
  a = []

  with open("in.txt", "r") as file:
    lines = file.read().split(sep)

    for line in lines:
      elems = line.split(" ")
      if "at" in elems:
        xy = tuple(map(int, elems[3].split(",")))
        a.append((1, elems[0], xy))
      elif "between" in elems:
        a.append((3, elems[0], (elems[3], elems[5])))
      else:
        xy = tuple(map(int, elems[2].split(",")))
        a.append((2, elems[0], (elems[4], xy)))

  a = sorted(a, key=lambda x: x[0])

  sol1 = part1(a)
  print("part 1:", sol1)

  sol2 = part2(a)
  print("part 2:", sol2)
