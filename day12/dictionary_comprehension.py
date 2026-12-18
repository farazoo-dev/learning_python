names = ["ali", "faraz", "usman"]

length = {name: len(name)  for name in names}
print(length)

books = ["harry-potter", "song of ice and fire", "godfather"]

length = {book: len(book) for book in books}

print(length)

marks = {"ali": 80, "sara": 90, "usman": 100}
passed = {name: mark for name, mark in marks.items() if mark >= 50 }
print(passed)

price = {"harry-potter" :800, "song of ice and fire":900, "godfather":1000}
cheap = { book : price for book, price in price.items() if price<=1000}
print(cheap)

prices = {"pen": 10, "book": 100}
with_tax = {item: price * 1.1 for item, price in prices.items()}
print(with_tax) 






prices = {"pen":50, "book":800 }
discount = {item: price - (price * 20  / 100) for item,price in prices.items()}
print(discount)

numbers = [2, 3, 4]

result = {n: n*2 for n in numbers}

print(result)

