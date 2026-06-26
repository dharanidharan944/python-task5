#1
"""l=[]
n=int(input("enter your length of list:"))
for i in range(n):
    elements=input("enter yourelement:")
    l.append(elements)
print(l)
highest=l[0]
for j in range(l):
        if j>highest:
            highest=i
print("highest value:",highest) """
#2
l=[1,2,1]
for i in range(len(l)):
    for j in range(i+1,len(1)):
        if l[i]==l[j]:
print("duplicate:",l[i])

    
