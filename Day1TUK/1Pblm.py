# Commit45 - Day 1
# Problem 1: Majority Element-I
# Platform: TakeUForward

class Solution:
    def majorityElement(self, nums):
        candidate = None
        count = 0

        for i in nums:
            if count == 0:
                candidate = i
                count += 1
            elif i == candidate:
                count += 1
            else:
                count -= 1

        return candidate


# Time Complexity: O(n)
# Space Complexity: O(1)
# Test Cases Passed: 197/197