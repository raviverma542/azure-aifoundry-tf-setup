def main():
    x = input("what's your name? ")
    hello(x)

def hello(to="world"):
    print("Hello, ", to)

if __name__ == "__main__":
    main()