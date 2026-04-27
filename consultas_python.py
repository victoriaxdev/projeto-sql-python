import csv

funcionarios = []
cargos = []
departamentos = []
dependentes = []
historico_salarios = []

# ---------------- FUNCIONARIOS ----------------
with open("funcionarios.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        funcionarios.append(row)

# ---------------- CARGOS ----------------
with open("cargos.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        cargos.append(row)

# ---------------- DEPARTAMENTOS ----------------
with open("departamentos.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        departamentos.append(row)

# ---------------- DEPENDENTES ----------------
with open("dependentes.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        dependentes.append(row)

# ---------------- SALARIOS ----------------
with open("historico_salarios.csv", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        historico_salarios.append(row)


# -------- FUNÇÃO AUXILIAR (OBRIGATÓRIA) --------
def nome_cargo(id_cargo):
    for c in cargos:
        if c["id_cargo"] == id_cargo:
            return c["nome_cargo"]


# --------------- EXERCÍCIO 6 ---------------
print("\n===== CONSULTA 6 =====")

media = {}

for h in historico_salarios:
    id_f = h["id_funcionario"]
    salario = float(h["salario"])

    media.setdefault(id_f, []).append(salario)

medias = {
    id_f: sum(valores) / len(valores)
    for id_f, valores in media.items()
}

maior_media = max(medias.values())

for id_f, valor in medias.items():
    if valor == maior_media:
        for f in funcionarios:
            if f["id_funcionario"] == id_f:
                print(f["nome"], valor)


# --------------- EXERCÍCIO 7 ---------------
print("\n===== CONSULTA 7 =====")

for f in funcionarios:
    if nome_cargo(f["id_cargo"]).lower() == "analista":

        count = 0

        for d in dependentes:
            if d["id_funcionario"] == f["id_funcionario"] and d["sexo"] == "F":
                count += 1

        if count == 2:
            print(f["nome"])

# --------------- EXERCÍCIO 8 ---------------
print("\n===== CONSULTA 8 =====")

melhor = []
maior_salario = 0

for f in funcionarios:
    if nome_cargo(f["id_cargo"]).lower() == "analista":

        for h in historico_salarios:
            if h["id_funcionario"] == f["id_funcionario"]:
                salario = float(h["salario"])

                if 5000 <= salario <= 9000:

                    if salario > maior_salario:
                        maior_salario = salario
                        melhor = [f["nome"]]

                    elif salario == maior_salario:
                        melhor.append(f["nome"])

for nome in melhor:
    print(nome, maior_salario)

# --------------- EXERCÍCIO 9 ---------------
print("\n===== CONSULTA 9 =====")

contagem = {}

for f in funcionarios:
    dep_id = f["id_departamento"]

    for d in dependentes:
        if d["id_funcionario"] == f["id_funcionario"]:
            contagem[dep_id] = contagem.get(dep_id, 0) + 1

maior = max(contagem, key=contagem.get)

for d in departamentos:
    if d["id_departamento"] == maior:
        print(d["nome_departamento"], contagem[maior])


# --------------- EXERCÍCIO 10 ---------------
print("\n===== CONSULTA 10 =====")

salarios = {}

for f in funcionarios:
    dep = f["id_departamento"]

    for h in historico_salarios:
        if h["id_funcionario"] == f["id_funcionario"]:
            salario = float(h["salario"])

            salarios.setdefault(dep, []).append(salario)

medias = {
    dep: sum(valores) / len(valores)
    for dep, valores in salarios.items()
}

ordenado = sorted(medias.items(), key=lambda x: x[1], reverse=True)

for dep, media in ordenado:
    for d in departamentos:
        if d["id_departamento"] == dep:
            print(d["nome_departamento"], round(media, 2))