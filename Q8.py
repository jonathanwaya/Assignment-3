import random
nums = [random.randint(1, 100) for _ in range(10)]
print("Numbers:", nums)
print("Average:", sum(nums) / len(nums))