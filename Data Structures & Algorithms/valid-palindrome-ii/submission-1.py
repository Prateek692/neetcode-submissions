
class Solution:
    def palindrome(self,s):
        a = 0
        b = len(s) - 1
        print(s)
        while a < b:
            if s[a] == s[b]:
                a += 1
                b -= 1
                continue
            else:
                return False
        return True

    def validPalindrome(self, s: str) -> bool:
        a = 0
        b = len(s) - 1
        while a < b:
            if s[a] == s[b]:
                a += 1
                b -= 1
            else:
                return self.palindrome(s[a+1:b+1]) or self.palindrome(s[a:b])
        return True
    
        