# Problem link: https://adventofcode.com/2026/day/2


# Read the provided input values from AOC
with open("input.txt", "r", encoding="utf-8") as file:
    instruct = file.read().strip()

print(f"Provided instructions:{instruct}")

# Create a char array of each char in the string
char_array = list(instruct)

print(char_array.sort())

color_map = {}
color_map["r"] = 0
color_map["o"] = 1
color_map["y"] = 2
color_map["g"] = 3
color_map["b"] = 4
color_map["v"] = 5

# Now we need to create a distance matrix that shows from each color (r,o,y,g,b,v) is from every other color.
#####################
r = 0
o = 1
y = 2
g = 3
b = 4
v = 5
# With each mapping to eachother. a color to itself is 6. If we start a color, say y, then want to get to red, we can only
# go forward and wrap around to another iteration of the color string. So for (y,r) we travel a distance of 4 (not 2).
# this means the pattern of the matrix will be
# 6 1 2 3 4 5
# 5 6 1 2 3 4
# 4 5 6 1 2 3
# 3 4 5 6 1 2
# 2 3 4 5 6 1
# 1 2 3 4 5 6

distance_matrix = [[0] * 6 for _ in range(6)]

start_num = 6

for i in range(6):
    init_num = start_num
    for j in range(6):
        if j == 0:
            distance_matrix[i][j] = start_num
            start_num -= 1
            init_num = (init_num + 1) % 7
        else:
            if init_num == 0 or init_num % 7 == 0:
                init_num += 1

            distance_matrix[i][j] = init_num % 7
            init_num += 1
print(distance_matrix)

total_distance = 0

cur_color = r
for color in char_array:
    total_distance += distance_matrix[cur_color][color_map.get(color)]
    cur_color = color_map.get(color)

print(f"Total Distance: {total_distance}")

# PART 2
# Get the counts of each char in the array

count_map = {}

for char in char_array:
    if char not in count_map:
        count_map[char] = 1
    else:
        count_map[char] += 1

max_distance = 6 + 6 * (count_map.get("r") - 1)
max_distance += 5 + (6 * (count_map.get("v") - 1))
max_distance += 5 + (6 * (count_map.get("b") - 1))
max_distance += 5 + (6 * (count_map.get("g") - 1))
max_distance += 4 + (6 * (count_map.get("o") - 1))

print(max_distance)


