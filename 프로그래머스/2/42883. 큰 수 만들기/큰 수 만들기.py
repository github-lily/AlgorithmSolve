def solution(number, k):
    stack = []

    for num in number:
        # 현재 숫자보다 작은 앞자리 숫자 제거
        while stack and k > 0 and stack[-1] < num:
            stack.pop()
            k -= 1

        stack.append(num)

    # 제거 횟수가 남았다면 뒤에서 제거
    if k > 0:
        stack = stack[:-k]

    return ''.join(stack)