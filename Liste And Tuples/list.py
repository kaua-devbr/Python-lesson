list = ["apple", "akash", "rohan", 7, False] 

print(len(list)) # Output: 5
print(f" {list[0]} and {list[1]}") # Output: apple and akash
print(list[0:2:2]) # Output: Apple
print(list[0::2]) # Output: Apple, Rohan, False


lista_math = [270, 91, 45, 310, 77]
lista_reverse = lista_math.copy()
lista_math.append(6)

print(lista_math)
lista_math.insert(3,8)
print(lista_math)
lista_math.sort()
print(lista_math)
lista_math.remove(91)
print(lista_math)
lista_math.pop(0) # 270
print(lista_math)


lista_reverse.reverse()
print(lista_reverse)