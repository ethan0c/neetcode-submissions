class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #bucketsort for grouping num based on freq
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        #dict stores frequency map
        buckets = [[] for _ in range(len(nums) + 1)] #build empty array
        for num, count in freq.items():
            buckets[count].append(num) #add each num to bucet

        result = []
        for i in range (len(buckets) -1, 0, -1):
            for num in buckets[i]:
                result.append(num)

                if len(result) == k:
                    return result