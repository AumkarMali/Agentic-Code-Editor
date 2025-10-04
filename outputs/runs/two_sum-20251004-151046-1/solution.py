def two_sum(nums, target):
    lookup = {}
    for i, x in enumerate(nums):
        y = target - x
        if y in lookup:
            return [lookup[y], i]
        lookup[x] = i
    return []
