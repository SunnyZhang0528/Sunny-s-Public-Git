#冒泡排序
lst=map(int,input().split())
def sort1(lst1):
        for i in range(len(lst1)):
                for j in range(i+1,len(lst1)):
                        if lst1[i]>lst1[j]:
                                lst1[i],lst1[j]=lst1[j],lst1[i]
#sort1(lst)

#查找排序
def sort2(lst2):
        for i in range(len(lst2)):
                mini=lst2[i]
                point=i
                for j in range(i+1,len(lst2)):
                        if lst2[j]<mini:
                                mini=lst2[j]
                                point=j
                lst2[i],lst2[point]=lst2[point],lst2[i]
#sort2(lst)

#插入排序
def sort3(lst3):
        for i in range(1,len(lst3)):
                complete=i-1
                current=lst3[i]
                j=complete
                while j>=0 and lst[j]>current:
                        lst3[j+1]=lst3[j]
                        j-=1
                lst3[j+1]=current 
#sort3(lst)

#列表倒续
#lst.reverse()
def reverse1(lst4):
        answer=[]
        for i in range(len(lst4)-1,-1,-1):
                answer.append(lst4[i])
        return answer
#print(reverse1(lst))