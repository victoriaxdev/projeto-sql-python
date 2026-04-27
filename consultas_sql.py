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

# ---------------- Exercício 1 ----------------
print("\n====== CONSULTA 1.1: FUNCIONARIOS ======")
cursor.execute("""
SELECT * FROM funcionarios
ORDER BY nome ASC;
""")
for row in cursor.fetchall():
    print(row)


print("\n====== CONSULTA 1.2 - CARGOS ======")
cursor.execute("""
SELECT * FROM cargos
ORDER BY nome_cargo ASC;
""")
for row in cursor.fetchall():
    print(row)


print("\n====== CONSULTA 1.3 - DEPARTAMENTOS ======")
cursor.execute("""
SELECT * FROM departamentos
ORDER BY nome_departamento ASC;
""")
for row in cursor.fetchall():
    print(row)


print("\n====== CONSULTA 1.4 - HISTORICO SALARIOS ======")
cursor.execute("""
SELECT * FROM historico_salarios
ORDER BY id_funcionario ASC, mes ASC;
""")
for row in cursor.fetchall():
    print(row)


print("\n====== CONSULTA 1.5 - DEPENDENTES ======")
cursor.execute("""
SELECT * FROM dependentes
ORDER BY nome ASC;
""")
for row in cursor.fetchall():
    print(row)

# ---------------- Exercício 2 ----------------
print("\n====== CONSULTA 2 ======")
cursor.execute("""
SELECT 
    f.nome, 
    c.nome_cargo, 
    d.nome_departamento,
    dep.nome
FROM funcionarios f
JOIN cargos c ON f.id_cargo = c.id_cargo
JOIN departamentos d ON f.id_departamento = d.id_departamento
LEFT JOIN dependentes dep ON f.id_funcionario = dep.id_funcionario;
""")

for row in cursor.fetchall():
    print(row)

# ---------------- Exercício 3 ----------------
print("\n====== CONSULTA 3 - AUMENTO SALARIAL ======")

cursor.execute("""
SELECT DISTINCT f.nome
FROM historico_salarios h1
JOIN historico_salarios h2 
    ON h1.id_funcionario = h2.id_funcionario
    AND h1.mes > h2.mes
JOIN funcionarios f 
    ON f.id_funcionario = h1.id_funcionario
WHERE h1.salario > h2.salario;
""")

for row in cursor.fetchall():
    print(row)
    
# ---------------- Exercício 4 ----------------
print("\n====== CONSULTA 4 - MEDIA IDADE FILHOS POR DEPARTAMENTO ======")

cursor.execute("""
SELECT 
    d.nome_departamento,
    AVG(dep.idade) AS media_idade_filhos
FROM departamentos d
JOIN funcionarios f 
    ON d.id_departamento = f.id_departamento
JOIN dependentes dep 
    ON f.id_funcionario = dep.id_funcionario
GROUP BY d.nome_departamento
ORDER BY media_idade_filhos DESC;
""")

for row in cursor.fetchall():
    print(row[0], round(float(row[1]), 2))

# ---------------- Exercício 5 ----------------
print("\n====== CONSULTA 5 - ESTAGIARIOS COM FILHOS ======")

cursor.execute("""
SELECT DISTINCT f.nome
FROM funcionarios f
JOIN cargos c 
    ON f.id_cargo = c.id_cargo
JOIN dependentes d 
    ON f.id_funcionario = d.id_funcionario
WHERE c.nome_cargo = 'Estagiário';
""")

for row in cursor.fetchall():
    print(row)
    