function multiply_id(value, id)
  local result = ""
  local carry = 0

  for i = #value, 1, -1 do
    local digit = tonum(sub(value, i, i))
    local total = digit * id + carry
    result = tostr(total % 10) .. result
    carry = flr(total / 10)
  end

  if carry > 0 then
    result = tostr(carry) .. result
  end

  return result
end

function _init()
  local input = {
    57,57,55,57,76,78,57,45,43,
    78,43,76,43,78,57,45,57,76,
    43,43,76
  }

  cars = {}
  local by_id = {}

  for id in all(input) do
    local car = by_id[id]

    if car == nil then
      car = {id, 0}
      by_id[id] = car
      add(cars, car)
    end

    car[2] = car[2] + 1
  end

  answer = "1"

  for rank = 1, 3 do
    local best = nil

    for car in all(cars) do
      if not car[3] and (best == nil or car[2] > best[2]) then
        best = car
      end
    end

    best[3] = rank
    answer = multiply_id(answer, best[1])
  end
end

function _draw()
  cls(1)
  
  line(0, 96, 127, 96, 5)

  for index, car in ipairs(cars) do
    local x = 2 + (index - 1) * 21
    local id = car[1]
    local count = car[2]

    local color = car[3] and 11 or 8
    rectfill(x, 79, x + 17, 89, color)

    circfill(x + 4, 92, 3, 6)
    circfill(x + 13, 92, 3, 6)

    for i = 0, count - 1 do
      local bottom = 78 - i * 11
      rectfill(x + 3, bottom - 9, x + 14, bottom, 9)
      line(x + 4, bottom - 8, x + 13, bottom - 8, 10)
    end

    print(id, x + 5, 101, 7)
  end

  print("part 1: " .. answer, 2, 113, 7)
end