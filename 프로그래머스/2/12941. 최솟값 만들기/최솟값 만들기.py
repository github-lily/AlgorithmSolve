def solution(A,B):
    n = len(A)

    A.sort()
    B.sort(reverse = True)
    ans = 0
    
    for i in range(n) :
        ans += A[i]*B[i]
    
    return ans