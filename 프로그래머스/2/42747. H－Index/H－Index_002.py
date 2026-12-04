def solution(citations):
    citations.sort(reverse=True)

    h = min(citations[0], len(citations))  

    while h >= 0:
        cnt = 0  

        for c in citations:
            if c >= h:
                cnt += 1
            else:
                break

        if cnt >= h:
            return h

        h -= 1