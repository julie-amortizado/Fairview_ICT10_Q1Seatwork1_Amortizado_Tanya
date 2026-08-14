# Seatwork 1
from pyscript import display, document


fullname = 'Tanya Julien Amores Amortizado'  # String
age1 = 15  # Integer
height = 167.4  # Float
countries2 = ['Sweden', 'Italy', 'Germany']  # List
is_new_student = False 
dictionary6 = {'favorite_color':'Yellow', 'fav_car_brand':'Ferrari', 'shoe_size':8, 'best_friend':'Maiselle Marin'}
favs_fruit = ['Pear', 'Dragonfruit', 'Melon', 'Mango', 'Pomelo']
days_week = ('Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')  # Tuple


display(f'Hello! My name is {fullname}. I am {age1} years old.', target= 'result')
document.getElementById('result').innerHTML = f'<b>Hello! My name is {fullname}</b>. If you were to ask, <i>am I a new student?</i> {is_new_student}, I am not. I have been in OB since 2023 and I am now <b>{age1} years old</b>, currently standing at <b>{height} cm</b> tall, and some of the countries I would like to visit in the future are {countries2}. To mention, these are some fun facts about me!: {dictionary6}. For my favorite fruits, I really love {favs_fruit}! Every month, I take note of what I have planned for these days: {days_week}.'