

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        memo = {}


        def can(i):
            if i == n:
                return True
            if i in memo:
                return memo[i]

            for w in wordDict:
                #does the word match
                matches = (s[i:i + len(w)] == w)

                if not matches:
                    continue #no -> skip the word 
                
                #step 2 it matched, now ask helper at landing spot
                landing = i + len(w) 
                rest_works = can(landing) #

                #step 3 : combine
                if rest_works:
                    memo[i] = True
                    return True 

            memo[i] = False
            return False

        return can(0)

