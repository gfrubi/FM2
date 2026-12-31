import matplotlib.pyplot as plt
import numpy as np

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de FM2.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black'})
colores = ['#B45309', '#73ADA8', '#0F766E', '#1F4E79']
trazos = [(0, (1, 1)), (0, (5, 1.5)), (0, (5, 1.5, 1, 1.5)), '-']

def sn_delta(n,x,T):
    """
    Implementación escalar de la serie truncada hasta orden $n$ de la serie de Fourier de la función delta de dirac con período $T$.
    """
    sn_delta = np.ones(len(x))/T
    for k in range(1,n+1):
        sn_delta += (2/T)*np.cos((2*np.pi*k*x)/T)
    return sn_delta

T = 2*np.pi
t = np.linspace(-3*T/2,3*T/2,1201)

fig, ax = plt.subplots(figsize=(6.3,2.7))
for k in range(4):
    ax.plot(t, sn_delta(k,t,T), color=colores[k], ls=trazos[k], label=r'$S_{%d}(t)$' % k, lw=1.2)
ax.axhline(0, color='#5B6470', lw=0.5)
ax.set_xticks([j*T/2 for j in range(-3,4)], ['$-3T/2$','$-T$','$-T/2$','$0$','$T/2$','$T$','$3T/2$'])
ax.set_yticks([-1/T,0,1/T,3/T,5/T,7/T], ['$-1/T$','$0$','$1/T$','$3/T$','$5/T$','$7/T$'])
ax.set_xlim(-3*T/2,3*T/2)
ax.set_xlabel(r'$t$')
ax.set_ylabel(r'$S_n(t)$')
ax.legend(loc='center left', bbox_to_anchor=(1.0,0.5), frameon=False)
fig.savefig("../figs/fig-Fourier-serie-Dirac.pdf", bbox_inches='tight')
