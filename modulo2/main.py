"""
# PROJETO 2 — CHAT COM MEMÓRIA PERSISTENTE

## Criar um programa que simula um chat via terminal entre o usuário e um sistema.

## O programa deve:
- Ler um histórico de mensagens salvo em arquivo `.txt` no início da execução
- Exibir todo o histórico no terminal antes de iniciar a nova conversa
- Entrar em um loop contínuo de conversa
- Receber mensagens do usuário
- Gerar uma resposta simples e determinística do sistema (sem uso de IA)
- Encerrar a conversa quando o usuário digitar "/stop"

## Regras obrigatórias:
- Cada mensagem do usuário e cada resposta do sistema devem ser salvas em uma nova linha do arquivo `.txt`
- O programa não pode perder o histórico ao ser encerrado
- O histórico deve ser reaproveitado em execuções futuras
- Dicionários para representar mensagens (ex: {"role": "human", "content": "..."} )
"""

from pathlib import Path

from engenharia_de_ia_com_python import carregar, salvar
from engenharia_de_ia_com_python.historico import formatar_role

CAMINHO = Path(__file__).parent / "historico.txt"


def responder(mensagem: str) -> str:
    return mensagem[:5]


def main() -> None:
    historico = carregar(CAMINHO)

    print("------Historico-----")
    for msg in historico:
        print(f"{formatar_role(msg['role'])}: {msg['content']}")
        print("=" * 15)

    entrada_usuario = input("Human: ")
    while entrada_usuario.lower().strip() != "/stop":
        resposta = responder(entrada_usuario)
        print(f"AI: {resposta}")
        salvar(
            CAMINHO,
            [
                {"role": "human", "content": entrada_usuario},
                {"role": "ai", "content": resposta},
            ],
        )
        entrada_usuario = input("Human: ")


if __name__ == "__main__":
    main()
