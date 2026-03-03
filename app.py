#https://github.com/syriacoppola25-its/verificagit.git

with open("input.txt", "r") as file:
    testo = file.read()
    righe = testo.split("\n")
    print(len(righe))
