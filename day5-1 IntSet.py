class IntSet(object):
    def __init__(self):
        self.vals=[]

    def insert(self,num):
        if num in self.vals:
            pass
        else:
            self.vals.append(num)

    def member(self,num):
        if num in self.vals:
            return True
        else:
            return False

    def remove(self,num):
        try:
            self.vals.remove(num)
        except ValueError:
            print(str(num)+' not found!')

    def getMembers(self):
        return self.vals[:]

    def __str__(self):
        if len(self.vals)==0:
            return "{}"
        self.vals.sort()
        result='{'+str(self.vals[0])
        for i in range(1,len(self.vals)):
            result+=','+str(self.vals[i])
        return result+'}'

    def union(self,other : IntSet):
        self_copy=IntSet()
        self_copy.vals=self.vals[:]
        other_copy=other.vals[:]
        for num in other_copy:
            self_copy.insert(num)
        return self_copy

    def __len__(self):
        return len(self.vals)

#testing
lst=map(int,input().split())
s=IntSet()
for num in lst:
    s.insert(num)
    print(s.getMembers())
s1,s2=IntSet(),IntSet()
s1.vals=[1,2,3,4]
s2.vals=[1,2,3,5]
s3=s1.union(s2)
print(s1.getMembers(),s2.getMembers(),s3.getMembers())
print(s1.member(1))
s1.remove(1)
print(s1.member(1))
s1.remove(1)
