# CHAPTER 04 — Lists and Tuples

# Exercise 1 — Store seven fruits entered by the user.
# 1. Create an empty list called fruits.
# 2. Use a for loop with range(7) to ask for one fruit at a time.
# 3. Inside the loop, read the fruit name with input() and add it to fruits with append().
# 4. After the loop, print the complete list.

# Additional Task

# CRUD For fruits

fruits = []
list = 0

def type_fruit():   
    quantity_fruit = int(input("Type how many fruits you want add in your list: "))
    for number in range (1,quantity_fruit + 1): # repeat seven times, 1 to 7
        fruit = input(f"{number} - Type a Fruit: \t ").capitalize()

    # CONSTRUIR UM TRATAMENTO DE ERRO PRA REPETIÇÃO

def delete_fruit():
    while True:
        remove_fruit = int(input("Type which fruit you want to delete: \t  "))
        if remove_fruit in fruits:
            confirm = input(f"Are you sure than want to remove \"{remove_fruit}\": [Y/N] \t")
        else:
            print(f"{remove_fruit} Not found")
            