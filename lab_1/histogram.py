import matplotlib.pyplot as plt

data = [75, 110, 142, 173, 223, 306, 454, 562]

plt.hist(data, bins=5)
plt.xlabel("Response Time (ms)")
plt.ylabel("Frequency")
plt.title("Latency Histogram")
plt.show()