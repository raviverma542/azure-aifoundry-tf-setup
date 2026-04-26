names = []

for i in range(5):
    name = input("Enter a name: ")
    names.append(name)

for name in sorted(names):
    print("Hello, ", name)    