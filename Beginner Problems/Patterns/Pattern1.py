# 896. Pattern 1
# Given an integer n. You need to recreate the pattern given below for any value of N. Let's say for N = 5, the pattern should look like as below:

# *****
# *****
# *****
# *****
# *****

# Technique
# 1. For the outer loop, count the number of rows / lines.
# 2. For the inner loop, count the number of columns & connect them somehow to the rows.
# 3. Whatever you want to print, print it in the inner loop.
# 4. Observe symmetry [Optional]

class solution():
    def pattern1(self,n):
        for i in range(n):
            for j in range(n):
                print("*",end="")
            print()

sol = solution()          
sol.pattern1(5)
