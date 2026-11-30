def solution(t, p):
    
    ans = 0
    n = len(p)
    m = len(t)
    
    for i in range(m-n+1) :
        if int(t[i:i+n]) <= int(p) :
            ans += 1
    
    return ans