import matplotlib.pyplot as plt
import numpy as np

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de FM2.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black'})
azul, ambar, gris = '#1F4E79', '#B45309', '#5B6470'

alpha = 1.
t = np.linspace(-3,3,601)
omega = np.linspace(-6,6,601)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.3,2.1))
ax1.plot(t, np.exp(-alpha*t**2), color=azul, lw=1.2)
ax1.set_xticks(range(-3,4), ['$%d$' % j for j in range(-3,4)])
ax1.set_yticks([0,0.5,1], ['$0$','$0{,}5$','$1$'])
ax1.set_ylim(0,1.1)
ax1.set_xlabel(r'$t$')
ax1.set_ylabel(r'$f(t)$')

ax2.plot(omega, np.sqrt(np.pi/alpha)*np.exp(-omega**2/(4*alpha)), color=ambar, lw=1.2)
ax2.set_xticks(range(-6,7,2), ['$%d$' % j for j in range(-6,7,2)])
ax2.set_yticks([0,1,np.sqrt(np.pi)], ['$0$','$1$',r'$\sqrt{\pi}$'])
ax2.set_ylim(0,1.1*np.sqrt(np.pi))
ax2.set_xlabel(r'$\omega$')
ax2.set_ylabel(r'$\tilde{f}(\omega)$')
fig.tight_layout(w_pad=2.5)
fig.savefig("../figs/fig-transformada-Fourier-gaussiana.pdf", bbox_inches='tight')
