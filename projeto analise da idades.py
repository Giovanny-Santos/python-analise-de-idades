RH = {'Setor A': [22, 26, 30, 30, 35, 38, 40, 56, 57, 65],
 'Setor B': [22, 24, 26, 33, 41, 49, 50, 54, 60, 64],
 'Setor C': [23, 26, 26, 29, 34, 35, 36, 41, 52, 56],
 'Setor D': [19, 20, 25, 27, 34, 39, 42, 44, 50, 65]}

RHA = {}
RHB = {}
RHC = {}
RHD = {}
idade = 0
RHA1 = 0
RHB1 = 0
RHC1 = 0
RHD1 = 0
RHE1 = 0
for i in range(10):
    RHA[i] = list(RH.values())[0][i]
    RHB[i] = list(RH.values())[1][i]
    RHC[i] = list(RH.values())[2][i]
    RHD[i] = list(RH.values())[3][i]


RHA1 = sum(RHA.values()) / len(RHA)
RHB1 = sum(RHB.values()) / len(RHB)
RHC1 = sum(RHC.values()) / len(RHC)
RHD1 = sum(RHD.values()) / len(RHD)
RHE1 = (RHA1 + RHB1 + RHC1 + RHD1) / 4

for i in range(10):
    if RHA[i] > RHE1:
        idade += 1
    if RHB[i] > RHE1:
        idade += 1
    if RHC[i] > RHE1:
        idade += 1
    if RHD[i] > RHE1:
        idade += 1

print(RHA1)
print(RHB1)
print(RHC1)
print(RHD1)
print(RHE1)
print(idade)