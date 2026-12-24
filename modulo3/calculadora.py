from modulo3.salva_log import log

#Preços modelos a cada milhão de tokens:
PRECOS_MODELOS = {
    "gpt-4.1-mini": {"input": 0.8, "output": 4},
    "claude-4-opus": {"input": 8, "output": 25},
}

#Função que calcula os custos
def calcula_custo_tokens_mensal(
    modelo: str,
    tokens_system_prompt: int,
    media_tokens_input: float,
    media_tokens_output: float,
    media_mensagens_dia: float,
) -> float:
    if modelo not in PRECOS_MODELOS:
        raise ValueError(f"Modelo desconhecido: {modelo}. Use um destes: {', '.join(PRECOS_MODELOS)}")

    total_tokens_input = 0
    total_tokens_output = 0

    for num_da_msg in range(1, round(media_mensagens_dia) + 1):
        total_tokens_input += (
            tokens_system_prompt
            + num_da_msg * media_tokens_input
            + (num_da_msg - 1) * media_tokens_output
        )
        total_tokens_output += media_tokens_output

    custo_input_modelo = PRECOS_MODELOS[modelo]["input"]
    custo_output_modelo = PRECOS_MODELOS[modelo]["output"]

    custo_total_input = custo_input_modelo * total_tokens_input / 1_000_000
    custo_total_output = custo_output_modelo * total_tokens_output / 1_000_000

    custo_total_geral = (custo_total_input + custo_total_output) * 30

    log(modelo, tokens_system_prompt, media_tokens_input, media_tokens_output, custo_total_geral)

    return custo_total_geral

#Primeira mensagem:
## Input: System prompt + Mensagem usuário 1
## Output: Resposta da IA 1

#Segunda mensagem:
## Input: System prompt + Mensagem usuário 1 + Resposta da IA 1 + Mensagem do usuário 2
## Output: Resposta da IA 2

#Terceira mensagem:
## Input: System prompt + Mensagem usuário 1 + Resposta da IA 1 + Mensagem do usuário 2 + Resposta da IA 2 + Mensagem do usuário 3
## Output: Resposta da IA 3

