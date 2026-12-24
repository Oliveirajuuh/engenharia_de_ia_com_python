#Função que salva no arquivo os logs
def log(
    modelo: str,
    tokens_system_prompt: int,
    tokens_input: float,
    tokens_output: float,
    custo: float,
) -> None:

    """
    Salva logs no arquivo "logs.txt"
    """
    log_texto = (
        f"Modelo: {modelo} | Tokens System Prompt: {tokens_system_prompt} "
        f"| Tokens Input: {tokens_input} | Tokens Output: {tokens_output} | Custo: {custo:.2f}\n"
    )

    with open("./modulo3/logs.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(log_texto)