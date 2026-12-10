from pathlib import Path

def read_input(input_file):
  outlist = []
  with open(input_file, "r") as file:
    for line_number, line in enumerate(file, start=1):
      line = line.strip()
      
      if not line:
        continue
      
      outlist.append(line)
      
  return outlist

waypoints = 'roygbv'
program = read_input("advent-of-code-2026/day2_input.txt")[0]
#5306 too high
#program = 'roygbv'
#program = 'vbgyor'
#program = 'vvvvvv'

def part1(waypoints, program):
  running_total = 0

  running_string = waypoints
  for line in program:
    for character in line:
      if len(running_string) < len(waypoints) + 1:
        running_string += waypoints

      position = running_string[1:].index(character) + 1
      #print(f"running_string: {running_string}, character: {character}, position: {position}")
      running_total += position

      running_string = running_string[position:]

  return running_total

print(part1(waypoints, program))

#program = 'rybryb'
#program = 'vrvbvg'
#program = 'groovyyoyo'
#program = 'roygbvroygbvroygbv'
#program = 'brgvvbbrbvgbgbrggoogrrrgvborrbrrrogrvbgobrrrgrbgrbvgrvrrgbb'
def part2(waypoints, program):
  running_total = 0

  counts = {character: 0 for character in waypoints}
  for value in program:
      counts[value] = counts.get(value, 0) + 1

  process_order = waypoints[1:] + waypoints[0]

  new_program = ''.join(character * counts[character] for character in reversed(process_order))

  max_distance = part1(waypoints, new_program)

  return max_distance

print(part2(waypoints, program))