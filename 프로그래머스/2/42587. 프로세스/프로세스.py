def solution(priorities, location):
    priors = [[] for _ in range(10)]
    n = len(priorities)

    for i in range(n):
        priors[priorities[i]].append(i)

    cnt = 0
    last = -1

    for tmp in priors[::-1]:
        if tmp:
            tmp = [t for t in tmp if t > last] + [t for t in tmp if t <= last]

            for t in tmp:
                cnt += 1
                last = t

                if t == location:
                    return cnt

    return -1