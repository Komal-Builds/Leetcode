class Solution(object):
    def permuteUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result = []
        nums.sort()  # Sort to group identical elements together
        used = [False] * len(nums)

        def backtrack(path):
            if len(path) == len(nums):
                result.append(list(path))
                return

            for i in range(len(nums)):
                # Skip if the element is already in the current path
                if used[i]:
                    continue
                
                # Skip duplicate elements if the previous identical element wasn't used
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue

                used[i] = True
                path.append(nums[i])
                backtrack(path)
                
                # Backtrack
                path.pop()
                used[i] = False

        backtrack([])
        return result
