import socket
import threading

target = input("Hedef IP gir: ")
print(target, "taranıyor...\n")

acik_portlar = []

def port_tara(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        print("Açık port:", port)
        acik_portlar.append(port)

    s.close()

# Thread listesi
threads = []

for port in range(1, 1025):
    t = threading.Thread(target=port_tara, args=(port,))
    threads.append(t)
    t.start()

# Tüm threadlerin bitmesini bekle
for t in threads:
    t.join()

print("\nToplam açık port:", len(acik_portlar))
print("Açık portlar:", acik_portlar)
