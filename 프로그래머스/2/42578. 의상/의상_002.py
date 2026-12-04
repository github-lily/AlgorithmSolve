
def solution(clothes):
    dic = dict()
    
    for cloth, typ in clothes :
        if typ not in dic :
            dic[typ] = 0
        dic[typ] += 1
    
    ans = 1
    for d in dic.values() :
        ans *= (d+1)
        
    return ans - 1
    