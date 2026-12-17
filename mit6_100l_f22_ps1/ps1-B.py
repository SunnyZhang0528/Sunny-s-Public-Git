yearly_salary,portion_saved,cost_of_dream_home,semi_annual_raise=map(float,input().split())
amount_saved,count,portion_down_payment,r,current_month_salary=0,0,0.25,0.05,yearly_salary/12
while amount_saved<cost_of_dream_home*portion_down_payment:
    if count%6==0 and count!=0:
        current_month_salary*=(1+semi_annual_raise)
    amount_saved+=current_month_salary*portion_saved+amount_saved*r/12
    count+=1
print(count)