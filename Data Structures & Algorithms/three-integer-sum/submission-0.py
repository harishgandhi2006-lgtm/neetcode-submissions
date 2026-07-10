class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()
        res = []
        
        for i in range(len(nums)):
            # 1. Skip duplicate values for the anchor 'i'
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            # 2. Initialize j and k fresh inside the loop for this specific 'i'
            j = i + 1
            k = len(nums) - 1
            
            while j < k:
                current_sum = nums[j] + nums[k]
                target = -nums[i]
                
                if current_sum < target:
                    j += 1
                elif current_sum > target:
                    k -= 1
                else:
                    # 3. Found a valid triplet! Append it as a nested list
                    res.append([nums[i], nums[j], nums[k]])
                    
                    # 4. Move j past duplicate numbers to avoid duplicate triplets
                    while j < k and nums[j] == nums[j + 1]:
                        j += 1
                    # 5. Move k past duplicate numbers
                    while j < k and nums[k] == nums[k - 1]:
                        k -= 1
                        
                    # 6. Standard inward step after finding a match
                    j += 1
                    k -= 1
                    
        return res

           