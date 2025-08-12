# %%
def par_impar(numero:int):
    if numero % 2 == 0:
        return "Par"
    else:
        return "Ímpar"
    
        
numero = input("Digite um número: ")
numero = int(numero)

resultado = par_impar(numero)

print(f"O número {numero} é {resultado}.")