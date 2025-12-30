def flatten_generator(lst):
    for item in lst:
        if isinstance(item, list):
            yield from flatten_generator(item)
        else:
            yield item

nested_list = [1, [2, [3, 4], 5], [6, 7], 8]
flat_list = list(flatten_generator(nested_list))
print(flat_list)

