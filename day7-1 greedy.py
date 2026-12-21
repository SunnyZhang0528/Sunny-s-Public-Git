#类定义
class Item(object): 
    def __init__(self, n, v, w): 
        self.name = n 
        self.value = float(v) 
        self.weight = float(w) 
    def getName(self): 
        return self.name 
    def getValue(self): 
        return self.value 
    def getWeight(self): 
        return self.weight 
    def __str__(self): 
        result = '<' + self.name + ', ' + str(self.value) + ', ' + str(self.weight) + '>' 
        return result

def value(item): 
    return item.getValue() 
def weightInverse(item): 
    return 1.0 / item.getWeight() 
def density(item): 
    return item.getValue() / item.getWeight()

#贪心算法
def greedy(items: list,maxWeight,keyFunction):
    itemsCopy=sorted(items, key=keyFunction, reserve=True)
    totWeight, totValue=0, 0
    result=[]
    for i in range(len(itemsCopy)):
        if totWeight+itemsCopy[i].getWeight()<=maxWeight:
            result.append[itemsCopy[i]]
            totWeight+=itemsCopy[i].getWeight()
            totValue+=itemsCopy[i].getValue()
    return result,totValue

#暴力求解法
#全幂集生成器
import numpy

def genPowerset(length):
    res=[]
    for i in range(2**length):
        res.append(list(str(bin(i)))[2:])
    return res

def calcValue(items: list,maxWeight):
    res=genPowerset(len(items))
    maxValue=0
    result=[]
    for lst in res:
        totWeight,totValue=0,0
        for i in range(len(lst)):
            totWeight+=int(lst[len(lst)-1-i])*items[i].getWeight()
            totValue+=int(lst[len(lst)-1-i])*items[i].getValue()
        if totWeight<=maxWeight and totValue>maxValue:
            maxValue=totValue
            result=lst
    return maxValue,result

print(genPowerset(3))
