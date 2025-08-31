import matplotlib.pyplot as plt
import numpy as np
 
#START-BIT(0) B0 B1 B2 B3 B4 B5 B6 B7 STOP-BIT(1)
 
#2  - 50  - 00110010 
 
#3  - 51  - 00110011 

#2  - 50  - 00110010 
 
entrada_binaria = [
    [0,0,1,0,0,1,1,0,0,1],
    [0,1,1,0,0,1,1,0,0,1],
    [0,0,1,0,0,1,1,0,0,1]
]
 
bps = 9600
tempo_bit = 1 / bps  # segundos
 
def plot_waveform_ms(lista_bits):
    ttl = []
    rs232 = []
    for byte in lista_bits:
        ttl.extend(byte)
        rs232.extend([12 if b==0 else -12 for b in byte])
 
    t = np.arange(0, len(ttl)) * tempo_bit * 1000  # converte para ms
   
    plt.figure(figsize=(12,6))
   
    plt.subplot(2,1,1)
    plt.step(t, ttl, where='post')
    plt.ylim(-0.5, 1.5)
    plt.title("Sinal TTL - 9600 bps")
    plt.xlabel("Tempo (ms)")
    plt.ylabel("Nível")
   
    plt.subplot(2,1,2)
    plt.step(t, rs232, where='post')
    plt.ylim(-15, 15)
    plt.title("Sinal RS-232 - 9600 bps")
    plt.xlabel("Tempo (ms)")
    plt.ylabel("Tensão (V)")
   
    plt.tight_layout()
    plt.show()
 
plot_waveform_ms(entrada_binaria)
