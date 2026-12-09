number = [2,3,4,5,6]
evens = [n for n in number if n % 2 == 0]
doubled = [n * 2 for n in number]
print(doubled)
print(evens)

names =["ali", "faraz", "sara"  ]
big_names = [name.title() for name in names ]
print(big_names)