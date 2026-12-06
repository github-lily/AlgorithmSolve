def solution(s):
    text = []
    
    for i in range(len(s)) :
        if not text :
            text.append(s[i])
            
        elif text[-1] == s[i] :
            text.pop()
        
        else :
            text.append(s[i])
            
    if text :
        return 0
    
    return 1