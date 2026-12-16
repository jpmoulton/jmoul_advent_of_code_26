
# https://adventofcode.com/2026/day/1

# This problem is the top-k most frequent elements and the reverse of that (bottom k most frequent elements
# However in this case k is just 3



count_map = {}

ids = []


with open("ids.txt", "r", encoding="utf-8") as file:
    for line in file:
        ids.append(int(line))

for num in ids:
    if num not in count_map:
        count_map[num] = 1
    else:
        count_map[num] += 1


# Creating an array of empty arrays, with each index (i) being 
# the actual count of the values and the value at index i being an array of 
# the ids/num with that particular count.
count_list = [[] for _ in range(len(ids) + 1)]

for key,value in count_map.items():
    count_list[value].append(key)

print(count_list)

###################################################
# Part 1 Answer
# Top 3 most frequent IDs multiplied together
###################################################
result_p1 = 1
value_list_p1 = []
num_values_p1 = 0
for values in reversed(count_list):
    if len(values) != 0:
        for num in values:
            if num_values_p1 < 3:
                num_values_p1 += 1
                result_p1 *= num
                value_list_p1.append(num)
print(f"RESULTING VALUE FOR PART 1: {result_p1}")
print(f"TOP 3 MOST FREQUENT: {value_list_p1}")

#################################################
# Part 2 Answer
# Top 3 least frequent IDs multiplied together
# Just don't reverse the list this time :P
#################################################
result_p2 = 1
value_list_p2 = []
num_values_p2 = 0
for values in count_list:
    if len(values) != 0:
        for num in values:
            if num_values_p2 < 3:
                num_values_p2 += 1
                result_p2 *= num
                value_list_p2.append(num)
print(f"RESULTING VALUE FOR PART 2: {result_p2}")
print(f"TOP 3 LEAST FREQUENT: {value_list_p2}")



