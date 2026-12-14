#get today's date
from datetime import date
today = date.today()

print(today)
print(today.day)
print(today.month)
print(today.year)

#turn a date into text
text = str(today)
print(text)

#turn text back into a date
from datetime import datetime


back = datetime.strptime("2026-12-14", "%Y-%m-%d").date()
print(back)
print(back.month)   
print(back.year)
print(back.day)

from datetime import datetime

text = "2026-03-05"
back = datetime.strptime(text, "%Y-%m-%d").date()

print(back)           
print(back.month)     

from datetime import datetime

text = "2006-04-04"
back = datetime.strptime(text, '%Y-%m-%d').date()

print("MY birth date:", back)