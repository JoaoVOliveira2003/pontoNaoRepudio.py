usuarios_autorizados = {
    "joao": "admin",
    "maria": "user",
    "ana": "user"
}

def verificar_permissao(usuario, acao):
    if usuario not in usuarios_autorizados:
        print(f"Acesso negado: {usuario} não está registrado.")
        return False
    
    nivel = usuarios_autorizados[usuario]
    
    if acao == "deletar_dados" and nivel != "admin":
        print(f"Acesso negado: {usuario} não tem permissão para {acao}.")
        return False
    
    print(f"Acesso permitido: {usuario} pode realizar {acao}.")
    return True


usuarios = ["joao", "maria", "ana", "pedro"]
acoes = ["visualizar_dados", "deletar_dados"]

for usuario in usuarios:
    for acao in acoes:
        verificar_permissao(usuario, acao)
