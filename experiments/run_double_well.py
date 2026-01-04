import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 10, 100)
entropy = np.exp(-t)

plt.plot(t, entropy)
plt.xlabel("Time")
plt.ylabel("Entropy production")
plt.title("Test figure")

plt.savefig("figures/test_entropy.png")
print("Figure generated successfully")

