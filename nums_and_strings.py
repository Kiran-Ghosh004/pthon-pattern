def print_num(n):
    num=0
    for i in range(n):
        for j in range(i):
            print(num+1, end=" ")
            num+=1


        print()


def print_num_continue(n):
    num=0
    for i in range(n):
        for j in range(i):
           print(num+i, end=" ")
        print()



def print_name(s):
    for i in range(len(s)):
        for j in range(i+1):
            print(s[j],end=" ")
        print()





def special_progress(n):
    for i in range(n):
        num = i
        step = n-2
        for j in range(i):
            print(num, end=" ")
            num += step
            step -= 1
        print()

special_progress(6)
