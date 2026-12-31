import matplotlib.pyplot as plt

# Estilo de los apuntes: fondo blanco, tipografía Computer Modern y paleta de FM2.tex
plt.rcParams.update({'font.family': 'serif', 'font.serif': ['cmr10'], 'mathtext.fontset': 'cm',
                     'axes.formatter.use_mathtext': True, 'font.size': 10, 'axes.edgecolor': '#5B6470',
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'xtick.color': '#5B6470', 'ytick.color': '#5B6470',
                     'xtick.labelcolor': 'black', 'ytick.labelcolor': 'black'})

azul = '#1F4E79'

fig, ax = plt.subplots(figsize=(3.2,1.7))
# c=0 en estas unidades; línea segmentada en el salto
ax.plot([-2,0], [0,0], color=azul, lw=1.4)
ax.plot([0,2], [1,1], color=azul, lw=1.4)
ax.vlines(0, 0, 1, color=azul, lw=0.8, ls=(0,(4,3)))
ax.set_xticks([0], ['$c$'])
ax.set_yticks([0,1], ['$0$','$1$'])
ax.set_ylim(-0.1,1.15)
ax.set_xlabel(r'$t$')
ax.set_ylabel(r'$H(t-c)$')
fig.savefig("../figs/fig-funcion-escalon.pdf", bbox_inches='tight')
