import matplotlib.pyplot as plt

x = [0, 30, 32, 22.5, 22.2, 21.9, 21.6, 21.25]
y = [0, 0, 0, 8.5, 10.1, 10.25, 10.5, 10.9]

plt.figure(figsize=(8, 6))
plt.plot(x, y, marker='o', linestyle='-', color='b')

plt.xlim([10, 40])
plt.xlabel("Voltage (V)")
plt.ylabel("Current (mA)")
plt.title("DIAC I-V Characteristics")
plt.grid(True, linestyle='--', alpha=0.7)

plt.savefig('diac_iv_characteristics.png')