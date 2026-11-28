class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq_1 = {}
        for char in s1:
            freq_1[char] = freq_1.get(char, 0) + 1

        need = len(freq_1)
        freq_2 = {}
        for i in range(len(s2)):
            freq_2, cur = {}, 0
            for j in range(i, len(s2)):
                freq_2[s2[j]] = freq_2.get(s2[j], 0) + 1
                if freq_1.get(s2[j], 0) < freq_2[s2[j]]:
                    break
                if freq_1.get(s2[j], 0) == freq_2[s2[j]]:
                    cur+=1
                if cur == need:
                    return True
        return False