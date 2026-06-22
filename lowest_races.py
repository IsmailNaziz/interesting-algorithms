"""
A race with 25 horses, you can make the horses run by 5 and you get the order
HWhat is the minmum of races to find the 3 fastest in the worst case ?

Problem parameters
top = 3
N = 25
number of elements per race k = 5

5 races:
o, x, x, o, o
x, x, o, o, o
x, o, o, o, o
o, o, o, o, o
o, o, o, o, o

wrong solution for the moment
"""

def solution(top, N, k):
    if top == 0:
        return 0 
    if N <= top:
        return 1

    p = N // k

    res = p + 1

    new_N = int(N - p*(p+1)/2 -1 + (N-N%k)%k)

    return res + solution(top-1, new_N, k)

if __name__ == "__main__":
    res = solution(3, 25, 5)
    print("res = ", res)