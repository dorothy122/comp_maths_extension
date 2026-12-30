import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import label, sum
import matplotlib as mpl
areaImg=0
import math

L=10
p=0.3
N=1
allClusters=np.array([])
mV=0
q = 0.3 # probability of additional long range connections
a = 0.3 # effect of distance on q
for _ in range (N):

	board=np.random.rand(L,L)
	m=board<p #Creates array where filled sites are True and empty ones are false

	lw, num = label(m) # lw = 2d array where each site it labelled with its clister, num = num clusters

	# determine long range connections

	for i in range(L):
		for j in range(L):
			site = m[i,j]

			if site != True:
				continue

			for b in range(i,L):
				for c in range(L):
					if b == i and c <= j:
						continue

					to_connect_site = m[b,c]

					if to_connect_site != True:
						continue

					# if already in same cluster
					if lw[i,j] == lw[b,c]:
						continue

					# determine distance
					r = np.sqrt((i-b)**2 + (j-c)**2)
					if r > 1: # so dont do nearest neighbours again
						P = q/(r**a)
						score = np.random.rand()
						if score < P:
							# join clusters (all of one change value)
							lw[lw == lw[i,j]] = lw[b,c]


	lw=lw[lw!=0]
	#lw.resize((L,L))

	b=max(lw) # largest cluster

	values, counts=np.unique(lw, return_counts=True)

	allClusters=np.append(counts,allClusters)

	mV=max(mV,max(values))






cnds=allClusters/(L**2*N)
n,sbins = np.histogram(allClusters,bins= [math.log(i) for i in (range(1,mV)  )])


s = 0.5*(sbins[1:]+sbins[:-1])
nsp = n/(L*N)
sxi = -1.0/np.log(p)
nsptheory = (1-p)**2*np.exp(-s/sxi)
plt.plot(s,nsp,'o',s,nsptheory,'-')
plt.xlabel('$s$')
plt.ylabel('$n(s,p)$') 
plt.show()



sizes, numberOfSize = np.unique(allClusters, return_counts=True)




hist, bins=np.histogram(sizes)


    

# L size of grid, P probability, S number of simulations
