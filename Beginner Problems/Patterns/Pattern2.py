# 953. Pattern 2
# Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

# *
# **
# ***
# ****
# *****

# Print the pattern in the function given to you.

class solution():
    def pattern1(self,n):
        for i in range(n):
            for j in range(i+1):
                print("*",end="")
            print()

sol = solution()          
sol.pattern1(5)