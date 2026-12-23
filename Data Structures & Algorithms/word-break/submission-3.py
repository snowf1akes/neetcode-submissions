from functools import lru_cache

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)

        @lru_cache(None) 
        def can(i):
            if i == n:
                return True
            for w in wordDict:
                if s[i:i + len(w)] == w and can(i + len(w)):
                    return True

            return False

        return can(0)

