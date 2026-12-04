"""Given an array of integers temperatures represents the daily temperatures, 
return an array answer such that answer[i] is the number of days you have to 
wait after the ith day to get a warmer temperature. If there is no future day for which this is possible, 
keep answer[i] == 0 instead.

Example 1:
Input: temperatures = [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]
Example 2:
Input: temperatures = [30,40,50,60]
Output: [1,1,1,0]"""


#Approach: Using stack
# TC: O(n)
# SC: O(n) (for using stack)

def dailyTemperatures(temperatures: list[int]) -> list[int]:

    result = [0] * len(temperatures)
    n = len(temperatures)
    
    stack= []
    

    for i in range(n-1, -1, -1):
        while stack and temperatures[i] >= temperatures[stack[-1]]:
            stack.pop()
            
        if stack:
            result[i] = stack[-1] - i

        stack.append(i)
         
    
    return result


#Approach: Brute force - forloops 
# TC: O(n^2)
# SC: O(1)
def dailyTemperatures(temperatures: list[int]) -> list[int]:

    result = [0] * len(temperatures)

    for i in range(len(temperatures)):
        for j in range(i+1, len(temperatures)):
            if temperatures[j]>temperatures[i]:
                result[i]=j-i
                break
    return result