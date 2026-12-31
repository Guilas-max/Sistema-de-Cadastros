import sqlite3


def conectar():
    banco = sqlite3.connect("Banco.db")

    return banco
    
        
