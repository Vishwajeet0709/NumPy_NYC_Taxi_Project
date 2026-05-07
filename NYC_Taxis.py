import numpy as np

taxi = np.genfromtxt('nyc_taxis.csv', delimiter=',',skip_header=True)

speed = taxi[:,7] / (taxi[:,8]/3600)

mean_speed = np.mean(speed)

print(mean_speed)

rides_feb = taxi[taxi[:,1]==2, 1]

print(rides_feb.shape[0])

print(taxi[taxi[:,-3]> 50, -3].shape[0])

print(taxi[taxi[:,6] == 2, 6].shape[0])

