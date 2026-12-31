from flask import Flask, render_template, request
import sqlite3
from banco import conectar 
from datetime import date


app = Flask(__name__)



def validar(nome, email, senha, nascimento):
    if nome.strip() == "":
        return "Digite seu nome."
    
    if len(nome) > 100:
        return "O nome é muito longo."

    if len(email) > 254 or "@" not in email or "." not in email.split("@")[-1]:
        return "Email inválido."

    if len(senha) < 8:
        return "A senha precisa ter pelo menos 8 caracteres."

    try:
        data = date.fromisoformat(nascimento)  # formato AAAA-MM-DD
    except ValueError:
        return "Data de nascimento inválida."

    if data > date.today():
        return "A data de nascimento não pode ser no futuro."

    return ""



@app.route("/register", methods=["GET", "POST"])
def register():

    mensagem = ""
    nome  = ""
    email = ""
    nascimento = ""


    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]
        nascimento = request.form["nascimento"]

        mensagem = validar(nome, email, senha, nascimento)


        if mensagem == "":
            banco = None
            
            try:
                banco = conectar()
                cur = banco.cursor()
                cur.execute("INSERT INTO cadastros (nome, email, senha_hash, nascimento) VALUES (?, ?, ?, ?)", (nome, email, senha, nascimento))
                banco.commit()
                


            except sqlite3.IntegrityError:
                mensagem = "Este email já foi cadastrado!"

            except sqlite3.Error as erro:
                print(f"Erro no banco {erro}")
        
            except Exception as erro:
                print(f"Algo deu errado {erro}")
        
        
            finally:
                if banco:
                    banco.close()


    return render_template("register.html", mensagem=mensagem, nome=nome, email=email, nascimento=nascimento)



app.run(debug=True)



# def login():

#     banco = None

#     email = input("E-mail: ").strip().lower()
#     senha = input("Senha: ")

#     try:
#         banco = conectar()
#         cur = banco.cursor()
#         cur.execute("SELECT id, nome, senha_hash FROM pessoas WHERE LOWER(email) = ? LIMIT 1", (email,),)

#         encontrou = False

#         for pessoa in cur:
#             encontrou = True

#             print("Login realizado com sucesso!")

#         if not encontrou:
#             print("Email ou senha inválido!")

#         banco.commit()
        

#     except sqlite3.Error as erro:
#         print(f"Erro no banco {erro}")

#     except Exception as erro:
#         print(f"Algo deu errado {erro}")


#     finally:
#         if banco:
#             banco.close()


