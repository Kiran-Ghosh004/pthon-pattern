def right_triangle(n):
    for i in range(n):
        for j in range(i):
            print("*", end=" ")
        print()


def left_triangle(n):
    for i in range(n):
        for j in range(n-1-i):
            print("*",end=" ")
        print()


def extra_star_triangle(n):
    k=1
    for i in range(n):
        for j in range(k):
            print("*", end=" ")
        k+=2
        print()


def full_triangle(n):
    for i in range(n):
        for j in range(n-1-i):
            print(" ",end=" ")
        for j in range(i):
            print("*",end=" ")
        for j in range(i+1):
            print("*",end=" ")
        print()
    for i in range(n):
        for j in range(i):
            print(" ",end=" ")
        for j in range(n-1-i):
            print("*",end=" ")
        for j in range(n-i):
            print("*",end=" ")
        print()

full_triangle(6)






