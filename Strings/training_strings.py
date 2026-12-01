# 1. Write a python program to display a user entered name followed by Good Afternoon using
# input() function.
# 2. Write a program to fill in a letter template given below with name and date.

# letter = '''
# Dear <|Name|>,
# You are selected!
# <|Date|>
# '''

# 3. Write a program to detect double space in a string.
# 4. Replace the double space from problem 3 with single spaces.
# 5. Write a program to format the following letter using escape sequence characters.
# letter = "Dear Harry, this python course is nice. Thanks!"



from datetime import date

name = str.capitalize((input("Type your name")))
date = date.today()

letter = f"""""
Dear {name}, \n You are selected for Python Course, \n  Congratulations!
\n\t{date}

"""

print(letter)