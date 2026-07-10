class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # Guard clause: if s1 is longer than s2, s2 cannot contain its permutation
        if len(s1) > len(s2):
            return False
        
        # Initialize frequency arrays of size 26 filled with 0s
        s1_count = [0] * 26
        s2_count = [0] * 26
        
        # 1. Populate s1_count, and populate s2_count for the VERY FIRST window
        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord('a')] += 1
            s2_count[ord(s2[i]) - ord('a')] += 1
            
        # 2. If the very first window matches, we are done immediately!
        # (This array comparison takes at most 26 steps)
        if s1_count == s2_count:
            return True
            
        # 3. Slide the fixed window across the rest of s2
        # 'left' tracks the index of the character being kicked out of the window
        left = 0
        for right in range(len(s1), len(s2)):
            # Add the new incoming character on the right to our window tally
            s2_count[ord(s2[right]) - ord('a')] += 1
            
            # Remove the outgoing character on the left from our window tally
            s2_count[ord(s2[left]) - ord('a')] -= 1
            
            # Move the left boundary forward to maintain the fixed window size
            left += 1
            
            # Compare the maps (O(26) operation)
            if s1_count == s2_count:
                return True
                
        return False