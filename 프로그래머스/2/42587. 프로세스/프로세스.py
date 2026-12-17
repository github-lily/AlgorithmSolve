def solution(priorities, location):
    # 우선순위 항목 저장 배열
    priors = [[] for _ in range(10)]
    n = len(priorities)
    
    for i in range(n) :
        priors[priorities[i]].append(i)
        
    # 우선순위 높은 순서대로 실행
    last = -1       # 가장 최근 실행
    cnt = 0         # 실행 순서
    
    for pri in priors[::-1] :
        if not pri :
            continue
        
        front = []      # 최근 실행보다 앞 순서
        back = []       # 최근 실행보다 뒷 순서
        for p in pri :
            # 뒷 순서
            if p > last :
                back.append(p)
            # 앞 순서(지나간거)
            else :
                front.append(p)
        
        # 같은 우선순위 내 실행 순서
        tmp = back + front

        # 실행 순서대로 돌면서 찾기
        for t in tmp :
            cnt += 1
            last = t

            if t == location :
                return cnt
            
    return -1
                
            
            
            
        