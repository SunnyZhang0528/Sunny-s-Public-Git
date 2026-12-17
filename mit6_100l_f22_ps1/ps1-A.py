yearly_salary,portion_saved,cost_of_dream_home=map(float,input().split())
amount_saved,count,portion_down_payment,r=0,0,0.25,0.05
while amount_saved<cost_of_dream_home*portion_down_payment:
    amount_saved+=yearly_salary/12*portion_saved+amount_saved*r/12
    count+=1
print(count)