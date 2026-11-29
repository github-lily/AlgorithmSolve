def solution(numbers):
    n = len(numbers)
    stack = []
    ans = [-1] * n
    stack.append(numbers[n-1])
    
    for i in range(n-2,-1,-1) :
        cur = numbers[i]
        while stack :
            if stack[-1] > cur :
                ans[i] = stack[-1]
                break
            stack.pop()     # 더 큰 수 나올때까지 팝
        stack.append(cur)
    return ans
            
            
        
        