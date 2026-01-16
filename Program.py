import sys

def cube(num):
    return num ** 3

if __name__ == "__main__":
    if len(sys.argv) > 1:
        num = int(sys.argv[1])
    else:
        num = int(input())

    print("Cube:", cube(num))
