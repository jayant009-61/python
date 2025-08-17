# # 1. Nested List Comprehension
# # Flatten the matrix using a list comprehension
# matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# flattened = [element for row in matrix for element in row]
# print("1. Flattened:", flattened)

# # 2. List Slicing with Negative Steps
# lst = [10, 20, 30, 40, 50, 60]
# result = lst[::-2]  # Reverse every second element from the end
# print("2. Reverse every 2nd:", result)

# # 3. Deep Copy vs Shallow Copy
# import copy
# a = [[1, 2], [3, 4]]
# b = copy.copy(a)
# c = copy.deepcopy(a)
# a[0][0] = 99
# print("3. Shallow Copy b:", b)
# print("3. Deep Copy c:", c)

# # 4. List Comprehension with Condition
# nums = [1, 2, 3, 4, 5, 6]
# squares = [x**2 for x in nums if x % 2 == 0]
# print("4. Even squares:", squares)

# # 5. Performance of List vs Generator
# a = [x*2 for x in range(10*6)]
# b = (x*2 for x in range(10*6))
# print("5. List and generator created. (Use memory profiler to compare)")

# # 6. List vs Tuple Mutation
# lst = [1, 2, 3]
# tpl = (1, 2, [3, 4])
# tpl[2].append(5)
# print("6. Tuple with mutable list:", tpl)

# # 7. Unpacking Lists
# data = [1, 2, 3, 4, 5]
# a, *b, c = data
# print("7. Unpacked -> a:", a, "b:", b, "c:", c)

# # 8. Sorting with Custom Key
# words = ['apple', 'banana', 'grape', 'kiwi']
# sorted_words = sorted(words, key=lambda x: x[-1])
# print("8. Sorted by last char:", sorted_words)

# # 9. Removing Duplicates (Order-Preserved)
# lst = [1, 2, 2, 3, 1, 4]
# seen = set()
# unique = [x for x in lst if not (x in seen or seen.add(x))]
# print("9. Unique with order:", unique)

# # 10. Zipping Unequal Lists
# from itertools import zip_longest
# a = [1, 2, 3]
# b = ['a', 'b']
# combined = list(zip_longest(a, b, fillvalue=None))
# print("10. Zip longest:", combined)