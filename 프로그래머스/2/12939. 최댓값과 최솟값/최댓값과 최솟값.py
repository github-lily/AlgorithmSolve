def solution(s):
    nums = s.split()
    nums = list(map(int,nums))

    return f'{min(nums)} {max(nums)}'