class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        need = [0] * 26
        have = [0] * 26
        for i in range(len(s1)):
            need[ord(s1[i]) - 97] += 1
            have[ord(s2[i]) - 97] += 1
        if need == have:
            return True
        for r in range(len(s1), len(s2)):
            have[ord(s2[r]) - 97] += 1
            have[ord(s2[r - len(s1)]) - 97] -= 1
            if need == have:
                return True
        return False
