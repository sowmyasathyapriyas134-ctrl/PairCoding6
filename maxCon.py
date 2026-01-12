"""Max Consecutive Ones III
Subscribe to TUF+

Hints
Company
Given a binary array nums and an integer k, flip at most k 0's.
Return the maximum number of consecutive 1's after performing the flipping operation.

Example 1
Input : nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0] , k = 3
Output : 10
Explanation : The maximum number of consecutive 1's are obtained only if we flip 
the 0's present at position 3, 4, 5 (0 base indexing).
The array after flipping
 becomes [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0].
The number of consecutive 1's is 10.
"""

def longestOnes(nums, k):
    l = 0
    z = 0
    ans = 0

    for r in range(len(nums)):
        if nums[r] == 0:
            z += 1

        while z > k:
            if nums[l] == 0:
                z -= 1
            l += 1

        if r - l + 1 > ans:
            ans = r - l + 1

    return ans
nums = list(map(int,input().split()))
k = int(input())
print(longestOnes(nums,k))