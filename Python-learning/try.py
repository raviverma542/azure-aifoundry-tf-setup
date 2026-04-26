# # 
# try:
#     x = int(input("whats x? "))
# except ValueError:
#     print("x is not a number")
# else:
#     print(f"x is {x}")
# #
 
# while True:
#  try:
#     x = int(input("whats x ?"))
#  except ValueError:   
#     print("x is not a number")
#  else:
#     print(f"x is {x}")
#     break

def int_get():
    while True:
        try:
            x=int(input("whats x: "))
        except ValueError:
            print("x is not a number")
        else:
            return x
def main():
    x=int_get()
    print(f"x is {x}")   

main()    