str = "harry"

print (len(str)) # Output:  5

count_1 = str.count("r")

print(count_1) # Output: 2

count_2 = str.count("r") + str.count("h")

print(count_2) # Output: 3

# CAPITALIZED

print(str.capitalize()) # Output: Harry

index = str.find("r")
print(index) # Output 2:

replaced = str.replace("r", "m")
print(replaced) # Output: hammy

print(f"{str} \n2{str}")
print(f"1 {str}\t{str}")
print(f"{str}\t\'{str}")
print(f"{str}\{str}")