import numpy as np
import matplotlib.pyplot as plt

phi = np.linspace(-0.5,1.5,100)
f = 8*phi**2*(1-phi)**2
f_prime = 16*phi-48*phi**2+32*phi**3
# Tracé
plt.figure(figsize=(8, 8))
save_fig = True
plt.rcParams['figure.constrained_layout.use'] = True
W = 7
plt.rcParams.update({
    	'figure.figsize': (W, W),
    	'font.size' : 20,'axes.labelsize': 20,'legend.fontsize': 16,'legend.framealpha' :1,'font.family': 'lmodern','text.usetex': True,
    	'text.latex.preamble': (r'\usepackage{lmodern}'),
    	'xtick.minor.size': 10,
    	'ytick.minor.size': 10,
    	'xtick.major.size': 12,
   	 'ytick.major.size': 12,
	}) 
plt.plot(phi,f,color='r')
#plt.plot(phi,f_prime, color='r',label=r"$f^\prime_{dw}$")
plt.xlabel(r'$\phi$', fontsize=30)
plt.ylabel(r'$f_{dw}$', rotation=0, fontsize=30, labelpad=10)
plt.ylim(-1,4)
plt.grid()

plt.show()


