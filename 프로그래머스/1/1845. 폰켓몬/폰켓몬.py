def solution(nums):
    n = len(nums) // 2
    nums = set(nums)
    
    return n if len(nums) >= n else len(nums) 
    