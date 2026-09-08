#Etapa 1 - Cadastro das Empresas e seus projetos
startups = {
    "nome": "Flare Solution",
    "etapa": "Aceleração",
    "inicio": "Abril 2026"
}
projetos_ativos = ["App Mobile","Signal Found"]

print("STARTUP:", startups["nome"], "Fase:", startups["etapa"])
print("Projeto em Andamento:", projetos_ativos[0], "Inicio", startups["inicio"])

#Etapa 2 - Mapeamento de Salas
#Sala Ocupada = 1 e Sala Livre = 0
salas = [
    [1,0],
    [0,1]
]
print("Status da Sala A1:", salas[0][0])
print("Status da sala A2:", salas[0][1])
print("Status da sala B1:", salas[1][0])
print("Status da Sala B2:", salas[1][0])
print("Classificação de Status: 1 = Ocupado e 0 = Livre")

#Etapa3 Leitura de Dados Operacionais
with open("dados.csv", "r", encoding="utf-8") as arquivo:
    cabecalho = arquivo.readline()
    linha1 = arquivo.readline()
    linha2 = arquivo.readline()
    linha3 = arquivo.readline()
    linha4 = arquivo.readline()

print(cabecalho)
print(linha1)
print(linha2)
print(linha3)
print(linha4)

#Etapa4-Painel Consolidado da Empresa
empresa_atual = startups["nome"]
custos = [
    float(linha.split(",")[1].strip())
    for linha in (linha1, linha2, linha3, linha4)
]
custo_total = sum(custos)

print("\nPAINEL CONSOLIDADO")
print("Empresa:", empresa_atual)
print("Sala ocupada: Sala A1")
print("Atual ocupante da Sala A1:", empresa_atual)
print(f"Total investido/gasto: R$ {custo_total:.2f}")