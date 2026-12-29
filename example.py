#Linear Search
'''numbers=[10,20,30,40,50]
num=40
def linearsearch(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            print("Element found in index",i)
            break
    else:
        print("Element not found")
linearsearch(numbers,num)'''

'''arr = [10, 20, 30, 40, 50]
num = 30
def linear_search(arr, target):
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1
result=linear_search(arr,num)
print(result)'''
        
#Binary Search
'''arr=[10,20,30,40,50,60]
target=50
def binary_search(arr,target):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:+
        
            return mid
        elif arr[mid]<target:
            low=mid+1
        elif arr[mid]>target:
            high=mid-1
    return -1
result=binary_search(arr,target)
if result!=-1:
    print(f"Target {target} found in index {result}")
else:
    print(f"Traget {target} not found")'''

#duplicate remove
'''arr=[10,20,30,20,10,40]
result=[]
def remove_duplicate(arr):
    for num in arr:
        if num not in result:
            result.append(num)
remove_duplicate(arr,result)
print(result)'''
#maximum and minimum
'''def find_max_min(arr):
    maximum = arr[0]
    minimum = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > maximum:
            maximum = arr[i]
        if arr[i] < minimum:
            minimum = arr[i]
    return maximum, minimum
arr = [5, 2, 9, 1, 7, 3]
maximum, minimum = find_max_min(arr)
print("Maximum:", maximum)
print("Minimum:", minimum)'''

#Bubble sort
'''def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
arr = [5, 3, 8, 1, 2]
result = bubble_sort(arr)
print(result)'''

#two sum
'''def two_sum(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return [i, j]
    return []
arr = [2, 7, 11, 15]
target = 9
result = two_sum(arr, target)
print(result)'''

#Sliding Window
'''arr = [2, 4, 6, 8, 10, 12]
k = 3
window_sum = sum(arr[:k])
max_sum = window_sum
for i in range(k, len(arr)):
    window_sum = window_sum - arr[i-k] + arr[i]
    max_sum = max(max_sum, window_sum)
print(max_sum)'''

#second largest
'''arr=[12,45,7,89,67]
largest=0;  #float('-inf')
second=0;   
for num in arr:
    if num>largest:
        second=largest
        largest=num
    elif (num>second and num!=largest):
        second=num
print(second)'''

#longest substring
'''s = "abcabcbb"
left = 0
seen = set()
maxlength= 0
for right in range(len(s)):
    char=s[right]
    while char in seen:
        seen.remove(s[left])
        left+=1
    seen.add(char)
    current_length=right-left+1;
    maxlength=max(maxlength,current_length)
print(maxlength)'''

#move all zero to end
'''arr=[0,4,0,2,7,0,9]
result=[]
count=0;
for num in arr:
    if num==0:
        count+=1
    else:
        result.append(num)
result.extend([0]*count)
print(result)'''
    
#move all zero to end [pointer method]
arr=[0,4,0,2,7,0,9]
pos=0
for i in range(len(arr)):
    if arr[i]!=0:
        arr[pos]=arr[i]
        pos+=1
while pos<len(arr):
    arr[pos]=0
    pos+=1
print(arr)
    
