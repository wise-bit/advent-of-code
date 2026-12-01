sep = "\n"


def fn():
  pass


# ---


def part1(a):
  d = dict()
  for i in a:
    if i not in d:
      d[i] = 1
    else:
      d[i] += 1
  ts = []
  for k, v in d.items():
    ts.append((k, v))
  ts = sorted(ts, key=lambda x: x[1], reverse=True)
  
  sol = ts[0][0] * ts[1][0] * ts[2][0]
  return sol


def part2():
  d = dict()
  for i in a:
    if i not in d:
      d[i] = 1
    else:
      d[i] += 1
  ts = []
  for k, v in d.items():
    ts.append((k, v))
  ts = sorted(ts, key=lambda x: x[1], reverse=False)
  
  sol = ts[0][0] * ts[1][0] * ts[2][0]
  return sol


if __name__ == "__main__":
  a = []

  with open("input01.txt", "r") as file:
    lines = file.read().split(sep)

    for line in lines:
      # print(line)
      a.append(int(line))

  sol1 = part1(a)
  print("part 1:", sol1)

  sol2 = part2()
  print("part 2:", sol2)
