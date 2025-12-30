d1 = {'a': 10, 'b': 20}
d2 = {'b': 5, 'c': 7}
d3 = {'b': 20, 'b': 30, 'c': 8}

merged_dict = {**d1, **d2, **d3}
total_sum = sum(merged_dict.values())

print("Merged Dictionary:", merged_dict)
print("Sum of all elements:", total_sum)

from collections import Counter

merged = Counter(d1) + Counter(d2) + Counter(d3)
print(sum(merged.values()))
