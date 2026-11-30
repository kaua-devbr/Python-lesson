a_1 = () # empy tuple

a_2 = (1,) # tuple with only one element needs a comam

a_3 = (1,7,2) # tuple wtih more than one element


a = (1,7,2)

print  (a.count(1)) # will return number of times 1 occurs in a Output: 1

tupla_math = (12, 7, 45, 12, 91,
              3, 7, 28, 45, 60,
              12, 8, 33, 7, 19,
              50, 3, 77, 28, 10)

print(len(tupla_math))

tupla_divison = len(tupla_math) / 4
print(tupla_divison)

print(tupla_math.index(12)) # This is only the first 12 than appear in the tuple
print(tupla_math.index(50))

# How do I find all the indices where 12 appears in the tuple ?

index_tupla = []

for index, value in enumerate(tupla_math):
    if value == 12:
        index_tupla.append(index)

print(index_tupla)
