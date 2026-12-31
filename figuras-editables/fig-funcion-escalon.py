import numpy as np
import matplotlib.pyplot as plt
plt.style.use('bmh')

def escalon(x,c):
    return 1*(x>=c)

c = 0
x = np.linspace(c-2,c+2,1000)
f = plt.figure(figsize=(8,6))
plt.plot(x,escalon(x,c),lw=2)
plt.xticks([0],['$c$'],fontsize=18)
plt.yticks([0,1],['0','1'])
plt.ylim(-0.1,1.1)
plt.grid(True)
#plt.legend(loc='best',fontsize=13)
plt.xlabel('$t$',fontsize=15)
plt.ylabel('$H(t-c)$',fontsize=15)
plt.savefig("../figs/fig-funcion-escalon.pdf")
