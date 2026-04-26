import random

# coin = random.choice(['heads', 'tails'])

# print(coin) 

# from random import choice

# coin = choice(['heads', 'tails'])
# print(coin)

# import random

# numb = random.randint(1, 10)
# print(numb)

alpha = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]
random.shuffle(alpha)
for x in alpha:
    print(x)