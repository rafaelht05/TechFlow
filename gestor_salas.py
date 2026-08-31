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