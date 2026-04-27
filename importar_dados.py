import mysql.connector
import csv
import os

conexao = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="123456#A",
    database="empresa"
)

if conexao.is_connected():
    print("Conectado ao banco de dados")

cursor = conexao.cursor()

# ---------------- CARGOS ----------------
with open("cargos.csv", newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)

    for linha in reader:
        cursor.execute(
            "INSERT IGNORE INTO cargos (id_cargo, nome_cargo) VALUES (%s, %s)",
            (linha[0], linha[1])
        )

print("- cargos inseridos")

# ---------------- DEPARTAMENTOS ----------------
with open("departamentos.csv", newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)

    for linha in reader:
        cursor.execute(
            "INSERT IGNORE INTO departamentos (id_departamento, nome_departamento) VALUES (%s, %s)",
            (linha[0], linha[1])
        )

print("- departamentos inseridos")

# ---------------- FUNCIONARIOS ----------------
with open("funcionarios.csv", newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)

    for linha in reader:
        cursor.execute(
            """INSERT IGNORE INTO funcionarios 
            (id_funcionario, nome, idade, id_cargo, id_departamento) 
            VALUES (%s, %s, %s, %s, %s)""",
            (linha[0], linha[1], linha[2], linha[3], linha[4])
        )

print("- funcionarios inseridos")

# ---------------- DEPENDENTES ----------------
with open("dependentes.csv", newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)

    for linha in reader:
        cursor.execute(
            """INSERT IGNORE INTO dependentes 
            (id_dependente, id_funcionario, nome, idade, sexo) 
            VALUES (%s, %s, %s, %s, %s)""",
            (linha[0], linha[1], linha[2], linha[3], linha[4])
        )

print("- dependentes inseridos")

# ---------------- HISTORICO SALARIOS ----------------
with open("historico_salarios.csv", newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)

    for linha in reader:
        cursor.execute(
            """INSERT IGNORE INTO historico_salarios 
            (id_salario, id_funcionario, mes, salario) 
            VALUES (%s, %s, %s, %s)""",
            (linha[0], linha[1], linha[2], linha[3])
        )

print("- historico_salarios inseridos")

# salvar tudo
conexao.commit()

cursor.close()
conexao.close()

print("TODOS OS DADOS FORAM INSERIDOS")