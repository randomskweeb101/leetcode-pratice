"""
LeetCode Problem: Single Number

Given a non-empty array of integers nums, every element appears twice except for one.
Find that single one.

Constraints:
- Must implement with linear runtime complexity O(n)
- Must use only constant extra space O(1)
- 1 <= nums.length <= 3 * 10^4
- -3 * 10^4 <= nums[i] <= 3 * 10^4
- Each element appears twice except one

Approach:
---------
Using XOR (Bitwise Exclusive OR) operation:
- XOR of two identical numbers is 0: a ^ a = 0
- XOR of any number with 0 is the number itself: a ^ 0 = a
- XOR is commutative and associative: a ^ b ^ a = (a ^ a) ^ b = 0 ^ b = b

When we XOR all numbers together, pairs cancel out (become 0) and only the single number remains.

Example: [4, 1, 2, 1, 2]
4 ^ 1 ^ 2 ^ 1 ^ 2 = 4 ^ (1 ^ 1) ^ (2 ^ 2) = 4 ^ 0 ^ 0 = 4

Time Complexity: O(n) - single pass through array
Space Complexity: O(1) - only using constant extra space
"""

from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        """
        Find the single number using XOR operation.
        
        Args:
            nums: List of integers where every element appears twice except one
            
        Returns:
            The single number that appears only once
        """
        result = 0
        for num in nums:
            result ^= num
        return result


# Test cases
def test_single_number():
    solution = Solution()
    
    # Test case 1: [2, 2, 1] -> 1
    assert solution.singleNumber([2, 2, 1]) == 1, "Test case 1 failed"
    print("✓ Test case 1 passed: [2, 2, 1] -> 1")
    
    # Test case 2: [4, 1, 2, 1, 2] -> 4
    assert solution.singleNumber([4, 1, 2, 1, 2]) == 4, "Test case 2 failed"
    print("✓ Test case 2 passed: [4, 1, 2, 1, 2] -> 4")
    
    # Test case 3: [1] -> 1
    assert solution.singleNumber([1]) == 1, "Test case 3 failed"
    print("✓ Test case 3 passed: [1] -> 1")
    
    # Test case 4: Negative numbers
    assert solution.singleNumber([-2, -2, -3, -3, 5]) == 5, "Test case 4 failed"
    print("✓ Test case 4 passed: [-2, -2, -3, -3, 5] -> 5")
    
    # Test case 5: Large array
    large_array = list(range(1, 1000)) * 2 + [1000]
    assert solution.singleNumber(large_array) == 1000, "Test case 5 failed"
    print("✓ Test case 5 passed: Large array with 1000 appearing once")
    
    # Test case 6: Single negative number
    assert solution.singleNumber([-5, 10, -5, 10, 3]) == 3, "Test case 6 failed"
    print("✓ Test case 6 passed: [-5, 10, -5, 10, 3] -> 3")
    
    print("\n✅ All test cases passed!")


if __name__ == "__main__":
    test_single_number()
