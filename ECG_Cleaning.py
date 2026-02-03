import matplotlib.pyplot as plt
import pandas as pd 
import numpy 


df = pd.read_csv("Lab2_ecg.csv")



x = df["t"]
lead_I = df["lead_I"]

lead_I -= numpy.mean(lead_I)
window_size = 8
signal = numpy.convolve(lead_I,numpy.ones(window_size)/window_size,mode='same')

signal = signal[0:500]
x = x[0:500]
lead_I = lead_I[0:500]

d = {'time': x, 'clean':signal, 'raw':lead_I}
df = pd.DataFrame(d)

df.to_csv('processed_ecg.csv', index = False)




plt.xlabel("Time(s)")
plt.ylabel("Voltage(V)")
plt.title("Cleaned and raw signal")
plt.plot(x,signal)
plt.plot(x,lead_I)
plt.show() 

