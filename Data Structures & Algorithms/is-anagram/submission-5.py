class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_set = set()
        j_set = set()
        s_dict = {}
        j_dict = {}
        if len(s) != len(t):
            return False
        for i,k in zip(s,t):
            if i in s_set:
                s_dict[i] += 1
            else:
                s_dict[i] = 0
            s_set.add(i)
            if k in j_set:
                j_dict[k] += 1
            else:
                j_dict[k] = 0
            j_set.add(k)

        if s_set == j_set:
            for s in s_set:
                if j_dict[s] != s_dict[s]:
                    return False
            return True
        else:
            return False
        