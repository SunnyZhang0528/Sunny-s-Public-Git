def merge(l1: list, l2: list):
    result=[]
    i,j=0,0
    while i<len(l1) and j<len(l2):
        if l1[i]<l2[j]:
            result.append(l1[i])
            i+=1
        else:
            result.append(l2[j])
            j+=1
    while i<len(l1):
        result.append(l1[i])
        i+=1
    while j<len(l2):
        result.append(l2[j])
        j+=1
    return result

def mergesort(l):
    if len(l)<2:
        return l[:]
    half=len(l)//2
    left=mergesort(l[:half])
    right=mergesort(l[half:])
    return merge(left,right)

l=list(map(int,input().split()))
print(mergesort(l))