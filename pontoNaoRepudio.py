import random
from datetime import datetime, timedelta

acerto = ["ok"]

Erro = [
    "Senha incorreta",
    "Usuário não encontrado",
    "Tentativa fora do horário permitido",
    "Erro de conexão com o servidor",
    "Cartão de ponto não reconhecido",
    "Biometria inválida",
    "Tentativa duplicada de registro",
    "Sessão expirada",
    "Acesso negado por falta de permissão",
    "Falha na comunicação com banco de dados"
]

MotivoSaida = [
    "Entrada",
    "Saída",
    "Almoço",
    "Pausa rápida",
    "Reunião",
    "Home office",
    "Médico",
    "Prova",
    "Acerto de ponto",
    "Feriado",
    "Atividade externa",
    "Intervalo",
    "Fim do expediente"
]

inicio = datetime.strptime('07:00:00', '%H:%M:%S')
fim = datetime.strptime('19:00:00', '%H:%M:%S')

ipDispositivo = '123.432.432-00'

usuarios = [
    {"cod": 1, "nome": "João"},
    {"cod": 2, "nome": "Maria"},
    {"cod": 3, "nome": "Carlos"}
]

for i in range(5):
    binario = random.choice([True, False])
    segundos_aleatorios = random.randint(0, int((fim - inicio).total_seconds()))
    horario_aleatorio = inicio + timedelta(seconds=segundos_aleatorios)
    
    usuario = random.choice(usuarios) 
    
    if binario:
        linha = f"{ipDispositivo} [{horario_aleatorio.strftime('%H:%M:%S')}] {random.choice(acerto)} {random.choice(MotivoSaida)}"
    else:
        linha = f"{ipDispositivo} [{horario_aleatorio.strftime('%H:%M:%S')}] {random.choice(Erro)} {random.choice(MotivoSaida)}"
    
    if usuario:
        linha += f" | Usuario: {usuario['cod']} - {usuario['nome']}"
    
    print(linha)
    
    with open("log.txt", "a") as f:
        f.write(linha + "\n")
