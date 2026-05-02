from colorama import Fore, Style, init

# Inicializa o colorama (necessário especialmente para Windows)
init()

def exibir_alerta(nivel):
    """
    Define a cor e a mensagem com base no nível do reservatório.
    """
    # Lista de configurações: (Mensagem, Cor)
    configuracoes = [
        ("Nível 1: Muito baixo (crítico)", Fore.RED),
        ("Nível 2: Baixo", Fore.YELLOW),
        ("Nível 3: Médio", Fore.GREEN),
        ("Nível 4: Alto", Fore.CYAN),
        ("Nível 5: Muito alto (alerta)", Fore.BLUE)
    ]

    # O índice da lista é o nível - 1
    mensagem, cor = configuracoes[nivel - 1]
    
    # Exibe a mensagem com a cor correspondente
    print(f"{cor}{mensagem}{Style.RESET_ALL}")

def simular_monitoramento():
    """
    Simula a leitura de todos os níveis do reservatório.
    """
    # Lista representando os níveis disponíveis para a simulação
    niveis_simulados = [1, 2, 3, 4, 5]

    print("--- Sistema de Monitoramento de Reservatório ---")
    
    for nivel in niveis_simulados:
        exibir_alerta(nivel)
    
    print("--- Simulação Finalizada ---")

# Execução do programa
if __name__ == "__main__":
    simular_monitoramento()