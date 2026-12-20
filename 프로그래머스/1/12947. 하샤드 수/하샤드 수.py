def solution(x):
    summ = 0
    num = x
    while num > 0 :
        summ += num % 10
        num //= 10
        
    if x % summ == 0 :
        return True
    
    return False