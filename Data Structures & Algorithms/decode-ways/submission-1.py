class Solution:
    def numDecodings(self, s: str) -> int:
        #memoization: aka if you've seen it cache it and use it if you've seen it. otherwise compute and store it. 
        memo = {}


        def dfs(i):
            #initlization for res 
            if i in memo:
                return memo[i]
            res = 0
            #base cases
            if i == len(s): #single digit only 
                return 1
            if s[i] == '0': #leading with 0 checker
                return 0
            #single digit
            res += dfs(i + 1)

                #double digit
                #10 ... 26
            if i + 1 < len(s): #length checker
                two = int(s[i:i+2])
                if 10 <= two <= 26:
                    res += dfs(i + 2)
            memo[i] = res
            return res

        return dfs(0)

            

        
        