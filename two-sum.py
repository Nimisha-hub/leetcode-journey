
from typing import List
class solution:
    def twoSum(self,nums:List[int],target:int) -> List[int]:
        previousMap = {} #val : index
        for i,n in enumerate(nums):
            diff = target -n
            if diff in previousMap:
                return [previousMap[diff],i]
            previousMap[n] = i

# User input
nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
target = int(input("Enter target: "))

obj = solution()
result = obj.twoSum(nums, target)

print("Output:", result)