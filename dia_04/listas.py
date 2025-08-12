# %%

idades = [28, 42, 43, 35, 39, 28, 38]
print(idades)

# %%

teo = ["Téo", "Calvo", 32, 1, "Casado", 2342.98]
print(teo)

# %%
type(teo)

# %%

print(teo[4])

# %%

idades = [28, 42, 43, 35, 39, 28, 38]
print("soma idades:", sum(idades))

print("qtde idades:", len(idades))

print("média idades:", sum(idades) / len(idades))

print("menor idade:", min(idades))

print("maior idade:", max(idades))

# %%

teo = ["Téo Calvo", 32, True, "Casado",
       ["estagiario", "ds jr.", "ds pl", "ds sr.", "head" ],
       [1500, 4000, 4550, 6500, 10000],
       ["Ana", "Maria", "Claudia"]]

print("tamanhdo de teo:", len(teo))

print(teo[6][0])

exs = teo[6]
primeira_ex = exs[0]
print("primeira ex:", primeira_ex)

# %%

tamanho = len(teo)
pos = tamanho - 1
teo[pos]

teo[pos][len(exs)-1]