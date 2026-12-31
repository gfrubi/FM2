import matplotlib.pyplot as plt
import numpy as np

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de FM2.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black'})
azul, ambar, gris = '#1F4E79', '#B45309', '#5B6470'

a = 1.
x = np.linspace(-3*a,3*a,601)
k = np.linspace(-4.5*np.pi/a,4.5*np.pi/a,1000) # número par de puntos: no incluye k=0

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.3,2.1))
# pulso cuadrado: segmentos horizontales, con líneas segmentadas en los saltos
for x1,x2,y in [(-3*a,-a,0),(-a,a,1),(a,3*a,0)]:
    ax1.plot([x1,x2], [y,y], color=azul, lw=1.4)
ax1.vlines([-a,a], 0, 1, color=azul, lw=0.8, ls=(0,(4,3)))
ax1.set_xticks([-a,0,a], ['$-a$','$0$','$a$'])
ax1.set_yticks([0,1], ['$0$','$1$'])
ax1.set_ylim(-0.1,1.15)
ax1.set_xlabel(r'$x$')
ax1.set_ylabel(r'$f(x)$')

ax2.axhline(0, color=gris, lw=0.5)
ax2.plot(k, 2*np.sin(k*a)/k, color=ambar, lw=1.2)
ax2.set_xticks([j*np.pi/a for j in (-4,-2,-1,0,1,2,4)],
               [r'$-\frac{4\pi}{a}$',r'$-\frac{2\pi}{a}$',r'$-\frac{\pi}{a}$','$0$',r'$\frac{\pi}{a}$',r'$\frac{2\pi}{a}$',r'$\frac{4\pi}{a}$'])
ax2.set_yticks([0,a,2*a], ['$0$','$a$','$2a$'])
ax2.set_xlabel(r'$k$')
ax2.set_ylabel(r'$\tilde{f}(k)$')
fig.tight_layout(w_pad=2.5)
fig.savefig("../figs/fig-transformada-Fourier-pulso-cuadrado.pdf", bbox_inches='tight')
