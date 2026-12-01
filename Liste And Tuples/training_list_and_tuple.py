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
        fruits.append(fruit)

    # CONSTRUIR UM TRATAMENTO DE ERRO PRA REPETIÇÃO

def delete_fruit():
    yes_answers = ("y","yes","yea")

    if not fruits:
            print("Your fruit list empty.")
            return

    while True:
         fruit = input("Which fruit you want to delete: \t").strip().capitalize()
         if fruit not in fruits:
              print(f"{fruit} was not found.")
              question = input("Would you like to try again[Y/N] ")

        else:
            question = input(f"")



type_fruit()
print(fruits)
delete_fruit()
print(fruits)