import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import label, sum
import matplotlib as mpl
areaImg=0
import math

L=30
N=100 # num simulations


def long_range(p,a,q):
	allClusters=np.array([], dtype=int)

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

		values, counts=np.unique(lw, return_counts=True) # store all cluster lables > size 1 (values) and there size (counts)

		allClusters=np.append(counts,allClusters) # store cluster sizes from all simulations

	return allClusters

# -------------
# EXPERIMENT 1
# -------------

Q = [0,0.0005,0.001, 0.002, 0.005, 0.01]

for q in Q:
	allClusters = long_range(0.5, 0.5, q)


	# calculate cluster num density
	maxS = np.max(allClusters)
	sizes = np.arange(1,maxS+1)
	cluster_number_densitys = []

	for s in sizes:
		size_s = allClusters[allClusters == s]
		Ns = len(size_s)

		cluster_num_density = Ns/(N*(L**2))
		cluster_number_densitys.append(cluster_num_density)


	cluster_number_densitys = np.array(cluster_number_densitys)

	# remove zeros
	mask = cluster_number_densitys > 0
	x = sizes[mask]
	y = cluster_number_densitys[mask]

	# gradient, intercept = np.polyfit(np.log(x), np.log(y), 1)
	# y_fit = np.exp(intercept)*x**gradient

	# plot
	points, = plt.loglog(x, y, 'o', markersize=3, label= (f"q = {q}"))
	# plt.loglog(x, y_fit, '--', color=points.get_color())

	print("max size for q = ", q, ": ", maxS)




plt.xlabel("s (log scale)", fontsize=13)
plt.ylabel("n(s,p) (log scale)", fontsize=13)
#plt.yscale("log")
plt.title(f"n(s,p) for a {L}x{L} Lattice", fontsize=14)
plt.legend(fontsize=13)

plt.xticks(fontsize=13)
plt.yticks(fontsize=13)

plt.show()





# cnds=allClusters/(L**2*N)
# n,sbins = np.histogram(allClusters,bins= [math.log(i) for i in (range(1,mV)  )])


# s = 0.5*(sbins[1:]+sbins[:-1])
# nsp = n/(L*N)
# sxi = -1.0/np.log(p)
# nsptheory = (1-p)**2*np.exp(-s/sxi)

# plt.plot(s,nsp,'o',s,nsptheory,'-')
# plt.xlabel('$s$')
# plt.ylabel('$n(s,p)$') 
# plt.show()

# sizes, numberOfSize = np.unique(allClusters, return_counts=True)


# hist, bins=np.histogram(sizes)

