import os
import sys
def GenDummy(name):
    dada = b'0'
    with open(name, "wb") as fuck:
        fuck.write(dada)
j=1
while True:
    GenDummy(f"{j}.bin")
    print(f"file {j} done")
    j+=1