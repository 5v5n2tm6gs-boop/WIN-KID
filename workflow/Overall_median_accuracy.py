import matplotlib.pyplot as plt
import numpy as np

# Nur zweite Spalte laden (usecols=1)
Daten  = np.loadtxt('/local/work/joe_beine/WIN-KID/Evaluation25/Evaluation25.csv',
                    delimiter=',', skiprows=1, usecols=1)

Daten2 = np.loadtxt('/local/work/joe_beine/WIN-KID/Evaluation50/Evaluation50.csv',
                    delimiter=',', skiprows=1, usecols=1)

Daten3 = np.loadtxt('/local/work/joe_beine/WIN-KID/Evaluation75/Evaluation75.csv',
                    delimiter=',', skiprows=1, usecols=1)

Daten4 = np.loadtxt('/local/work/joe_beine/WIN-KID/Evaluation100/Evaluation100.csv',
                    delimiter=',', skiprows=1, usecols=1)

# 23. Zeile (Index 22)
Y  = Daten[21]
Y2 = Daten2[22]
Y3 = Daten3[24]
Y4 = Daten4[25]

# Plot
x = [25, 50, 75, 100]
y = [Y, Y2, Y3, Y4]

plt.plot(x, y, marker='o')
plt.xlabel('Datensatzgröße')
plt.ylabel('Accuracy')
plt.xticks([25, 50, 75, 100])
plt.grid(True)
plt.legend(['Median'])
plt.show()
plt.savefig('/local/work/joe_beine/WIN-KID/Evaluation25/accuracy_plot.png')