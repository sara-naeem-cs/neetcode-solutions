class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        #Create dictionaries, one will add value and one will subtract value for each character
        cCount = {}

        for i in range(len(s)):
            if s[i] not in cCount:
                cCount[s[i]] = 0
            if t[i] not in cCount:
                cCount[t[i]] = 0

            cCount[s[i]] += 1
            cCount[t[i]] -=1

        for k,v in cCount.items():
            if v != 0:
                return False

        return True


















        """
        if (len(s) != len(t)):
            return False

        s = s.lower()
        t = t.lower()
        s_temp = [0]*26
        t_temp = [0]*26

        for char in s:
            s_temp[ord(char)-ord('a')] = s_temp[ord(char)-ord('a')] + 1

        for char in t:
            t_temp[ord(char)-ord('a')] = t_temp[ord(char)-ord('a')] + 1

        return t_temp == s_temp
        """

        