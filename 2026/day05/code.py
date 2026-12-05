sep = "\n"


def op(curr, btn):
  if "*" in btn:
    n = curr * int(btn[2:-1])
  elif "/" in btn:
    n = curr // int(btn[2:-1])
  elif "->" in btn:
    n = int(str(curr).replace(btn[1], btn[4]))
  elif "oct" in btn:
    n = int(format(curr, 'o'))
  elif "bksp" in btn:
    curr_str = str(curr)[:-1]
    if curr_str == "":
      n = 0
    else:
      n = int(curr_str)
  else:
    n = curr * 10 + int(btn[1])

  n = curr if n > 9999 else n
  return n


def iter_permutation(options, total_options):
  if total_options == 0:
    yield ()
    return

  for opt in options:
    for prev in iter_permutation(options, total_options - 1):
      yield (opt,) + prev


# ---


def part1(btns):
  all_results = set()
  for insts in iter_permutation(btns, 3):
    reg = 0
    for inst in insts:
      reg = op(reg, inst)
    all_results.add(reg)

  # print(all_results)
  sol = sum(all_results)
  return sol


def part2(btns):
  all_results = set()
  to_explore = [0]

  while to_explore:
    curr = to_explore.pop()
    for inst in btns:
      n = op(curr, inst)
      if n not in all_results:
        all_results.add(n)
        to_explore.append(n)

  sol = sum(all_results)
  return sol


if __name__ == "__main__":
  a = []

  with open("in.txt", "r") as file:
    line = file.read().split(sep)[0]
    a = line.split(" ")

  sol1 = part1(a)
  print("part 1:", sol1)

  sol2 = part2(a)
  print("part 2:", sol2)
