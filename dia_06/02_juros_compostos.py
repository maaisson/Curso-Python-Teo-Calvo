# %%

def juros_compostos(aporte:float, taxa:float, anos:int) -> float:
    '''juros_compostos serve para calcular o retorno financeiro a partir de um aporte.
    Deve-se considerar o valor, a taxa de juros atual e o tempo (em anos) para cálculo do valor a ser retornado.
    
    aporte: 
        um numero que representa o valor inicial investido
        (por exemplo, 1000 para R$ 1.000,00) 
    
    taxa: 
        um número float entre 0 e 1 que representa a taxa de juros 
        (por exemplo, 0.13 para 13%)
    
    anos: 
        um número inteiro >= 1 que representa o tempo que o investimento terá liquidez
        (por exemplo, 4 para 4 anos)
    '''
    return aporte * (1 + taxa) ** anos

# %%

juros_compostos(1000, 0.13, 4)

# %%

