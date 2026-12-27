import random
import numpy

#标准差计算
def sigma(numlist: list):
    ave=sum(numlist)/len(numlist)
    tot=sum((i-ave)**2 for i in numlist)
    return ave,tot**0.5

#进行一次模拟
def exp():
    x=random.random()
    y=random.random()
    if x**2+y**2<1:
        return True
    return False

#进行多次模拟并统计次数
def multyExp(num: int):
    count=0
    for _ in range(num):
        judge=exp()
        if judge:
            count+=1
    return count/num

def final(num1,num2):
    l=[]
    for _ in range(num2):
        l.append(multyExp(num1))
    return sigma(l)

#多次实验，直到精度达标
num1=100
stop=False
a,b=0,0
while not stop:
    print(num1)
    a,b=final(num1,1000)
    if b<0.01/1.96:
        stop=True
    num1*=2
    print(a*4,b)
print(a*4)

