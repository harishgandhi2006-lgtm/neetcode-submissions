class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        
        # 1. Run until pointers completely cross so we check the last element
        while left <= right:
            mid = (left + right) // 2
            
            # 2. Check for an immediate match
            if nums[mid] == target:
                return mid
            
            # 3. Determine if the LEFT half is normally sorted
            if nums[left] <= nums[mid]:
                # Check if target is perfectly trapped in the left envelope
                if nums[left] <= target < nums[mid]:
                    right = mid - 1  # Search left
                else:
                    left = mid + 1   # Search right
                    
            # 4. Otherwise, the RIGHT half must be normally sorted
            else:
                # Check if target is perfectly trapped in the right envelope
                if nums[mid] < target <= nums[right]:
                    left = mid + 1   # Search right
                else:
                    right = mid - 1  # Search left
                    
        return -1