def solution(sens):
    stack = []
    for s in sens :
        if s == ')' :
            if not stack :
                return False
            stack.pop()
        else :
            stack.append(s)
            
    if stack :
        return False
    
    return True