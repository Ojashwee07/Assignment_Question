# import random
# import re

# def demo_sets():
#     # Create sets
#     a = {1, 2, 3, 4}
#     b = set([3, 4, 5, 6])
#     c = set()              # empty set
#     frozen = frozenset(b)  # immutable set

#     print("a =", a)
#     print("b =", b)
#     print("c (empty) =", c)
#     print("frozen (frozenset) =", frozen)
#     print()

#     # Add / remove
#     a.add(5)
#     a.discard(10)   # no error if missing
#     try:
#         a.remove(2) # raises KeyError if missing
#     except KeyError:
#         pass
#     print("a after add/discard/remove:", a)

#     # Set operations
#     print("union:", a | b)                       # or a.union(b)
#     print("intersection:", a & b)                # or a.intersection(b)
#     print("difference a - b:", a - b)            # or a.difference(b)
#     print("symmetric difference:", a ^ b)        # or a.symmetric_difference(b)

#     # Subset / superset

#     # Create a random set of values
#     random_values = {random.randint(1, 10) for _ in range(5)}
#     print("Random values:", random_values)

#     # Reverse the random values using pop
#     reversed_values = set()
#     while random_values:
#         reversed_values.add(random_values.pop())
    
#     print("Reversed values:", reversed_values)
#     small = {3, 4}
#     print("small is subset of b:", small.issubset(b))
#     print("b is superset of small:", b.issuperset(small))

#     # Iteration (order is arbitrary)
#     print("elements in a:")
#     for elem in a:
#         print(" ", elem)

# def demo_comprehension():
#     # Set comprehension: unique squares of numbers
#     nums = [1, 2, 2, 3, 4, 4]
#     squares = {x * x for x in nums}
#     print("\nOriginal list:", nums)
#     print("Set comprehension (unique squares):", squares)

# if __name__ == "__main__":
#     demo_sets()
#     demo_comprehension()
#     # Find union of two sets
#     s1 = {1, 2, 3}
#     s2 = {3, 4, 5}
#     print("\nUnion of s1 and s2:", s1 | s2)  # or s1.union(s2)
    
#     # --- New: find words present in all 5 strings ---
#     def common_words_in_strings(strings):
#         """Return sorted list of words present in ALL provided strings.

#         Words are extracted with \w+ (alphanumeric + underscore) and compared
#         case-insensitively.
#         """
#         if not strings:
#             return []
#         sets = []
#         for s in strings:
#             words = re.findall(r"\w+", s.lower())
#             sets.append(set(words))
#         common = set.intersection(*sets)
#         return sorted(common)

#     def demo_common_words():
#         print("\nDemo: find words present in all 5 strings.")
#         try:
#             # Prompt user for 5 strings
#             strings = [input(f"Enter string {i+1}: ") for i in range(5)]
#             common = common_words_in_strings(strings)
#             if common:
#                 print("Words present in all 5 strings:")
#                 for w in common:
#                     print(" ", w)
#             else:
#                 print("No common words found across all 5 strings.")
#         except Exception:
#             # If interactive input isn't available, run an example
#             print("Non-interactive environment or input interrupted — running example.")
#             example = [
#                 "apple orange banana kiwi",
#                 "banana apple grape apple",
#                 "banana APPLE kiwi",
#                 "pear banana apple",
#                 "banana apple"
#             ]
#             for s in example:
#                 print(" ", s)
#             print("Common words:", common_words_in_strings(example))

#     # Run the demo for common words
#     demo_common_words()
