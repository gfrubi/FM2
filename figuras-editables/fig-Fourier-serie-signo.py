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

def sn_signo(m,x):
    """
    Implementación escalar de la serie truncada hasta orden m de la serie de Fourier de la función signo.
    """
    sn_signo = 0
    for k in range(m+1):
        sn_signo += (4/np.pi)*np.sin((2*k+1)*x)/(2*k+1)
    return sn_signo

x = np.linspace(-3*np.pi,3*np.pi,1201)

fig, ax = plt.subplots(figsize=(6.3,2.5))
# función signo periódica: un segmento horizontal por cada semiperiodo
for j in range(-3,3):
    ax.plot([j*np.pi,(j+1)*np.pi], [(-1)**j]*2, color='#5B6470', alpha=0.45, lw=3,
            solid_capstyle='butt', label=r'$f(\theta)$' if j==0 else None)
for k in range(4):
    ax.plot(x, sn_signo(k,x), color=colores[k], ls=trazos[k], label=r'$S_{%d}(\theta)$' % k, lw=1.2)
ax.axhline(0, color='#5B6470', lw=0.5)
ax.set_yticks([-1,0,1], ['$-1$','$0$','$1$'])
ax.set_xticks([j*np.pi for j in range(-3,4)], [r'$-3\pi$',r'$-2\pi$',r'$-\pi$','$0$',r'$\pi$',r'$2\pi$',r'$3\pi$'])
ax.set_xlim(-3*np.pi,3*np.pi)
ax.set_xlabel(r'$\theta$')
ax.set_ylabel(r'$S_n(\theta)$')
ax.legend(loc='center left', bbox_to_anchor=(1.0,0.5), frameon=False)
fig.savefig("../figs/fig-Fourier-serie-signo.pdf", bbox_inches='tight')
