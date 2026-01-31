"""count number of odds and even numbers """
arr = [34, 43, 67, 98, 21, 22, 23, 59]
even = odd = 0

for i in arr :
    if(i%2 == 0):
        even += 1
    else:
        odd += 1    

print(f"Even numbers are {even} and the odds are {odd}")    
   