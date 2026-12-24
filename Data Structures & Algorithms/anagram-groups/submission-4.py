class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:
            freq = [0] * 26 # array of 26 items all filled with zeros

            for char in s:
                freq[ord(char) - ord('a')] += 1 # ord convers it to ascii, this basically stores freq of each character.. example 1 under index 98 which is b or sumn

            key = tuple(freq) # freq list to a tuple
            if key not in groups:
                groups[key] = [] #no anagram for key "hat"

            groups[key].append(s) #theres an anagram for that key
        
        return list(groups.values())

        