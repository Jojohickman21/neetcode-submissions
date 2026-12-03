class Solution:
    def isPalindrome(self, s: str) -> bool:
        s2 = ''
        for i in s.lower():
            if i.isalnum():
                s2 += i
        left,right = 0, len(s2) - 1
        while left < right:
            if s2[left] != s2[right]:
                print(s2[left])
                print(s2[right])
                return False
            else:
                left += 1
                right += -1
                continue
        return True
            