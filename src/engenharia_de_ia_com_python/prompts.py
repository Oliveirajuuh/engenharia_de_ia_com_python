"""Montagem e validação de prompts do Prompt Packer."""


def montar_prompt(role: str, tom_de_voz: str, tarefa: str) -> str:
    return (
        f"Role: Você é um(a) {role} com experiência.\n"
        f"Tom de voz: Você deve falar {tom_de_voz}.\n"
        f"Tarefa: Você deve realizar a tarefa: {tarefa}.\n"
        "Instruções: Pense passo a passo antes de responder."
    )


def estimar_palavras(prompt: str) -> float:
    return len(prompt) / 6.11


def dentro_da_faixa(palavras_estimadas: float, maximo: int) -> bool:
    return maximo - 10 <= palavras_estimadas <= maximo + 10


def empacotar_prompt(
    role: str,
    tom_de_voz: str,
    tarefa: str,
    numero_maximo_de_palavras: int,
) -> tuple[str, float, bool]:
    prompt = montar_prompt(role, tom_de_voz, tarefa)
    palavras = estimar_palavras(prompt)
    return prompt, palavras, dentro_da_faixa(palavras, numero_maximo_de_palavras)
