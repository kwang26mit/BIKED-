# import pickle
import numpy 
import matplotlib.pyplot as plt
ssim = numpy.load("SSIM_sim_old.npy")

threshold = 0.8 # threshold
cleaned = set()
excluded = set()
NUM_OF_BIKES = len(ssim)
# print(NUM_OF_BIKES)
# print(ssim[0][0])
# print(ssim[1][1])
# print(ssim[100][100])
# above = [num for row in ssim for num in row if num > 1]
# plt.hist(ssim, bins = 500)
# plt.hist(numpy.array(above), bins = 500)

for bike1 in range(NUM_OF_BIKES):
    print(bike1)
    if bike1 not in excluded:
        cleaned.add(bike1)
    
    for bike2 in range(bike1 + 1, NUM_OF_BIKES):
        if bike2 not in excluded:
            if ssim[bike1][bike2] > threshold:
                excluded.add(bike2)
                
print("\n" + str(len(cleaned)))
print(len(excluded))


