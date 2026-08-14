# Seatwork 1
from pyscript import display, document


fullname = 'Sabine Vittoria S. Agacita' # string
age1 = '15 '# integer
height = '152 cm' # float
countries = ['United States', 'Italy', 'France'] # list
student_type = 'False' # boolean
dictionary = {'color': 'pink', 'car_brand': 'Toyota', 'shoe_size':'6', 'best_friend': 'Erfwirmsaly'} # dictionary
favorite_fruits = {"Mango", "Grapes", "Cantaloupe", "Apple", "Strawberry"} # set
daysoftheweek = ("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday") # tuple



display(f'Hello! My name is {fullname}. I am {age1} years old.', target='result') 

document.getElementById('result').innerHTML = f'Hello! My name is <i> {fullname} </i>. I am {age1} years old. I am {height}, and I want to visit {countries}. It is {student_type} that I am a new student at OB Montessori Center. Some more interesting facts about me are: {dictionary}. My favorite fruits are: {favorite_fruits}, and the days of the week are: {daysoftheweek}'


