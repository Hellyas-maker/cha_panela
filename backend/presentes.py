import pandas as pd

def listar_presentes():

    return pd.read_csv("database/presentes.csv")


def reservar_presente(presente, nome):

    df = pd.read_csv("database/presentes.csv")

    df.loc[df["presente"] == presente, "escolhido_por"] = nome

    df.to_csv("database/presentes.csv", index=False)