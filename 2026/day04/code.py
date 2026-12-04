sep = "\n"


# def cost(s):
#   substr = s
#   best_cost = len(s)

#   for i in range(len(s)):
#     if i > best_cost:
#       break

#     s_cut = s[i:]

#     # s2 = s_cut * 2
#     # next_index = s2.find(s_cut, 1)
#     # if next_index < len(s_cut):
#     #   curr_substr = s2[:next_index]
#     #   curr_cost = i + len(curr_substr)
#     #   if curr_cost < best_cost:
#     #     substr = curr_substr
#     #     best_cost = curr_cost
  
#     for p in range(1, len(s_cut) + 1):
#       if s_cut.startswith(s_cut[p:]):
#         overlap = len(s_cut) - p
#         if i > 0 and overlap < max(2, p):
#           break
#         curr_cost = i + p
#         if curr_cost < best_cost:
#           substr = s_cut[:p]
#           best_cost = curr_cost
#         break 

#   final_cost = len(substr)

#   # print(substr, final_cost)
#   return final_cost

def cost(s):
  substr = s
  for p in range(1, len(s) + 1):
    if s.startswith(s[p:]):
      substr = s[:p]
      break

  final_cost = len(substr)
  # print(substr, final_cost)
  return final_cost


def cost2(s):
  for p in range(1, len(s) + 1):
    substr = ["?"] * p
    valid = True

    for i, c in enumerate(s):
      if c == "?":
        continue

      pos = i % p
      if substr[pos] == "?":
        substr[pos] = c

      elif substr[pos] != c:
        valid = False
        break

    if valid:
      return p

  final_cost = len(s)
  # print(final_cost)
  return final_cost


def substitute_str(s, indexes, chars):
  a = list(s)
  for i in range(len(indexes)):
    a[indexes[i]] = chars[i]
  
  fin = "".join(a)
  return fin


def iter_permutation(options, total_spaces):
  if total_spaces == 0:
    yield ()
    return

  for opt in options:
    for prev in iter_permutation(options, total_spaces - 1):
      yield (opt,) + prev


# ---


def part1(barcodes):
  # print(barcodes)
  total_cost = 0

  for bar in barcodes:
    wildcards = [i for i, c in enumerate(bar) if c == "?"]
    options = list("roygbv")

    permutations = [
      substitute_str(bar, wildcards, combo)
      for combo in iter_permutation(options, len(wildcards))
    ]

    lowest_cost = len(bar)
    for p in permutations:
      curr_cost = cost(p)
      if curr_cost < lowest_cost:
        # print(p, curr_cost)
        lowest_cost = curr_cost

    total_cost += lowest_cost

  return total_cost


def part2(barcodes):
  bar = "".join(barcodes)

  lowest_cost = cost2(bar)

  return lowest_cost


if __name__ == "__main__":
  a = []

  with open("in.txt", "r") as file:
    lines = file.read().split(sep)

    for line in lines:
      a.append(line)

  sol1 = -1  # part1(a)  # too long to keep re-running
  sol2 = part2(a)

  # cost("rrbgrvoo")

  print("\n=====")

  print("part 1:", sol1)  # 8066
  print("part 2:", sol2)
