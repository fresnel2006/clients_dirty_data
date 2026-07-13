import numpy as np
import pandas as pd
from tabulate import tabulate

clients=pd.read_csv('clients_dirty_v2.csv')

clients["nom"]=clients["nom"].str.strip().str.lower()
clients["prenom"]=clients["prenom"].str.strip().str.lower()

clients["age"]=np.where(clients["age"].str.contains(r"\-",regex=True),clients["age"].replace(r"\-",'',regex=True),clients["age"])
clients["age"]=clients["age"].replace(r"[^0-9]+",pd.NA,regex=True)
clients["age"]=np.where((clients["age"]=='')|(clients["age"].str.contains(r"[^0-9]+",regex=True)),pd.NA,clients["age"])
clients["age"]=clients["age"].astype('Int64')

clients.loc[clients["age"] > 120, "age"] = pd.NA

clients["sexe"]=clients["sexe"].str.strip().str.lower()
clients["sexe"]=np.where(clients["sexe"].str.contains("[hm]"),"masculin",clients["sexe"])
clients["sexe"]=np.where(clients["sexe"].str.contains("f"),"feminin",clients["sexe"])
clients["sexe"]=np.where((clients["sexe"]!='feminin') & (clients["sexe"]!='masculin'),pd.NA,clients["sexe"])



clients["ville"]=clients["ville"].str.strip().str.lower()
for i in ['-','na','nan','inconnu']:
    clients["ville"]=clients["ville"].replace(i,pd.NA,regex=True)

clients["ville"]=np.where(clients["ville"]=='abidjann',"abidjan",clients["ville"])
clients["ville"]=np.where(clients["ville"]=='bouake',"bouaké",clients["ville"])
clients["ville"]=clients["ville"].astype('string')

clients["telephone"]=np.where(clients["telephone"].str.contains(r"\+225",regex=True),clients["telephone"].str.replace("\+225",'',regex=True),clients["telephone"])
clients["telephone"]=np.where(clients["telephone"].str.contains(r"[\s\-]+",regex=True),clients["telephone"].str.replace("[\s\-]+",'',regex=True),clients["telephone"])
clients["telephone"]=np.where(clients["telephone"].str.contains(r"[^0-9]+",regex=True),pd.NA,clients["telephone"])
clients["telephone"]=np.where(~clients["telephone"].str.contains(r"\d{10}",regex=True),pd.NA,clients["telephone"])
clients["telephone"]=clients["telephone"].astype('string')

clients["salaire"]=clients["salaire"].str.strip().str.lower()
clients["salaire"]=np.where(clients["salaire"].str.contains(r"[a-z\s\-]+",regex=True),clients["salaire"].str.replace(r"[a-z\s+\-]",'',regex=True),clients["salaire"])
clients["salaire"]=np.where(clients["salaire"].str.contains(r"\,",regex=True),clients["salaire"].str.replace(r"\,",'.',regex=True),clients["salaire"])
clients["salaire"]=np.where(clients["salaire"]=='',pd.NA,clients["salaire"])
clients["salaire"]=np.where(clients["salaire"].str.contains(r"[^0-9\.]",regex=True),pd.NA,clients["salaire"])

clients["salaire"]=clients["salaire"].astype("float64")

clients["departement"]=clients["departement"].str.strip().str.lower()


clients["ville"]=clients["ville"].str.strip().str.lower()

for i in ['inconnu', 'nan', 'na']:
    clients["departement"]=clients["departement"].replace(i,pd.NA,regex=True)

clients["departement"]=clients["departement"].astype('string')

clients["statut"]=clients["statut"].str.strip().str.lower()
clients["statut"]=clients["statut"].astype('string')

print(clients["statut"].unique())
clients=clients.drop_duplicates()
clients.to_csv("C:/Users/traore/Desktop/claude/je_merites_4.csv",index=False)
print(tabulate(clients,tablefmt="psql",headers="keys"))