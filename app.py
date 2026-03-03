#https://github.com/syriacoppola25-its/verificagit.git

with open("input.txt", "r") as file:
    testo = file.read()
    righe = testo.split("\n")
    parole = testo.split()
    print(len(righe))
    print(len(parole))
