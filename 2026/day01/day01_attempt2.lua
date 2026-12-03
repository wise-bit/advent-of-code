local input = {
  57,57,55,57,76,78,57,45,43,78,
  43,76,43,78,57,45,57,76,43,43,76
}

cars = {}
by_id = {}

function load_crate(id)
  local car = by_id[id]

  if car == nil then
    car = {id, 0}
    car.arrival = #cars + 1
    by_id[id] = car
    add(cars, car)
  end

  car[2] = car[2] + 1
  
    local index = 1
  while cars[index] ~= car do
    index = index + 1
  end

  while index > 1 do
    local ahead = cars[index - 1]
    local taller = car[2] > ahead[2]
    local wins_tie = car[2] == ahead[2] and car.arrival < ahead.arrival

    if not (taller or wins_tie) then
      break
    end

    cars[index] = ahead
    cars[index - 1] = car
    index = index - 1
  end
end

function highlight_winners()
  answer = "1"

  for rank = 1, min(3, #cars) do
    local best = nil

    for car in all(cars) do
      if car[3] == nil and (best == nil or car[2] > best[2]) then
        best = car
      end
    end

    best[3] = rank
    answer = multiply_id(answer, best[1])
  end
end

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
  next_index = 1
  ticks = 0
  answer = nil
end

function _update()
  if next_index > #input then
    return
  end

  ticks = ticks + 1
  if ticks == 9 then
    ticks = 0
    load_crate(input[next_index])
    next_index = next_index + 1
    
    if next_index > #input then
      highlight_winners()
    end
  end
end

function _draw()
  cls(1)

  line(0, 96, 127, 96, 5)

  local train_width = max(0, #cars * 21 - 3)
  local start_x = flr((128 - train_width) / 2)

  for index, car in ipairs(cars) do
    local x = start_x + (index - 1) * 21

    local color = car[3] and 11 or 8
    rectfill(x, 79, x + 17, 89, color)
    circfill(x + 4, 92, 3, 6)
    circfill(x + 13, 92, 3, 6)

    for i = 0, car[2] - 1 do
      local bottom = 78 - i * 11
      rectfill(x + 3, bottom - 9, x + 14, bottom, 9)
      line(x + 4, bottom - 8, x + 13, bottom - 8, 10)
    end

    print(car[1], x + 5, 101, 7)
  end

  local id = input[next_index]
  local label = id and "next " .. id or "done"
  print(label, 126 - #label * 4, 3, 7)

  if answer then
    print("part 1: " .. answer, 2, 113, 7)
  end
end