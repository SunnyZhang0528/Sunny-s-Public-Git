import matplotlib.pyplot as plt
import pylab

def findPayment(loan,r,m):
    return loan*((r*(1+r)**m)/((1+r)**m-1))

class Mortgage(object):
    def __init__(self,loan,annRate,months):
        self.loan=loan
        self.rate=annRate/12
        self.months=months
        self.paid=[0.0]
        self.outstanding=[loan]
        self.payment=findPayment(loan,self.rate,months)
        self.legend=None
        self.style=None

    def makePayment(self):
        self.paid.append(self.payment)
        reduction=self.payment-self.outstanding[-1]*self.rate
        self.outstanding.append(self.outstanding[-1]-reduction)

    def getTotalPaid(self):
        return sum(self.paid)

    def __str__(self):
        return self.legend[:]

    def plotPayments(self):
        plt.plot(self.paid[1:], self.style, label = self.legend)

    def plotBalance(self):
        plt.plot(self.outstanding, self.style, label=self.legend)

    def plotTotPd(self):
        totPd=[self.paid[0]]
        for i in range(1,len(self.paid)):
            totPd.append(totPd[-1]+self.paid[i])
        plt.plot(totPd, self.style, label=self.legend)

    def plotNet(self):
        totPd=[self.paid[0]]
        for i in range(1,len(self.paid)):
            totPd.append(totPd[-1]+self.paid[i])
        net=pylab.array(totPd)+pylab.array(self.outstanding)-pylab.array([self.loan]*len(self.outstanding))
        plt.plot(net, self.style, label=self.legend)

class Fixed(Mortgage):
    def __init__(self, loan, r, months):
        super().__init__(loan, r, months)
        self.legend='Fixed, ' + str(round(r* 100, 2)) + '%'
        self.style='k-'

class FixedWithPts(Mortgage):
    def __init__(self,loan,r,months,pts):
        super().__init__(loan,r,months)
        self.style='b-'
        self.pts=pts
        self.paid=[loan*(pts/100)]
        self.legend='Fixed, ' + str(round(r* 100, 2)) + '%, ' + str(pts) + ' points'

class TwoRate(Mortgage):
    def __init__(self, loan, r, months, teaserRate, teaserMonths):
        super().__init__(loan, teaserRate, months)
        self.style='r-'
        self.teaserRate=teaserRate
        self.teaserMonths=teaserMonths
        self.nextRate=r/12
        self.legend=str(round(teaserRate* 100, 2))+'% for '+str(teaserMonths)+' months, then '+str(round(r* 100, 2))

    def makePayment(self):
        if len(self.paid)==self.teaserMonths+1:
            self.rate=self.nextRate
            self.payment=findPayment(self.outstanding[-1],self.rate,self.months-self.teaserMonths)
        self.paid.append(self.payment)
        reduction=self.payment-self.outstanding[-1]*self.rate
        self.outstanding.append(self.outstanding[-1]-reduction)    

def compareMortgages(amt, years, fixedRate, pts, ptsRate, varRate1, varRate2, varMonths):
    mortgage1,mortgage2,mortgage3 = Fixed(amt, fixedRate, years*12), FixedWithPts(amt, ptsRate, years*12, pts), TwoRate(amt, varRate2, years*12, varRate1, varMonths)
    for i in range(years*12):
        mortgage1.makePayment()
        mortgage2.makePayment()
        mortgage3.makePayment()
    print(str(mortgage1)+':'+str(int(mortgage1.getTotalPaid())))
    print(str(mortgage2)+':'+str(int(mortgage2.getTotalPaid())))
    print(str(mortgage3)+':'+str(int(mortgage3.getTotalPaid())))
    plotMortgages(200000,[mortgage1,mortgage2,mortgage3])

def plotMortgages(amt, morts):
    def labelPlot(figure, title, xLabel, yLabel):
        plt.figure(figure)
        plt.title(title)
        plt.xlabel(xLabel)
        plt.ylabel(yLabel)
        plt.legend(loc='best')
        plt.savefig(title)

    for i in range(len(morts)):
        plt.figure('payment')
        morts[i].plotPayments()
        plt.figure('balance')
        morts[i].plotBalance()
        plt.figure('totPd')
        morts[i].plotTotPd()
        plt.figure('net')
        morts[i].plotNet()

    labelPlot('payment','payment','months','payment')
    labelPlot('balance','balance','months','balance')
    labelPlot('totPd','totPd','months','totPd')
    labelPlot('net','net','months','net')

compareMortgages(200000,30,0.07,3.25,0.05,0.045,0.095,48)



