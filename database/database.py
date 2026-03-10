import pandas as pd
import os

if not os.path.exists("database/convidados.csv"):
    
    df = pd.DataFrame(columns=["nome", "telefone", "quantidade"])
    df.to_csv("database/convidados.csv", index=False)

if not os.path.exists("database/presentes.csv"):

    df = pd.DataFrame(columns=["presente", "escolhido_por"])
    df.to_csv("database/presentes.csv", index=False)