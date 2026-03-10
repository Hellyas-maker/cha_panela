import pandas as pd

def salvar_convidado(nome, telefone, quantidade):
    
    novo = pd.DataFrame(
        [[nome, telefone, quantidade]],
        columns=["nome", "telefone", "quantidade"]
    )

    try:
        antigo = pd.read_csv("database/convidados.csv")
        dados = pd.concat([antigo, novo])
    except:
        dados = novo

    dados.to_csv("database/convidados.csv", index=False)