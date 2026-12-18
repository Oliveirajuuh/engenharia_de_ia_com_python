"""Módulo 2."""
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

with open("./modulo2/historico.txt", "r") as arquivo:
    historico = arquivo.read()


lista_mensagens = historico.split("\n")

historico = [
{"role": msg.split(": ")[0].lower(),
 "content": msg.split(": ")[1]
 }
  for msg in lista_mensagens[:-1]
  ]
novo_historico = []

print("------Historico-----")
for msg in historico:
    role = msg.get("role")
    content = msg.get("content")
    print(f"{role.capitalize()}: {content.capitalize()}")
    print("="*15)
entrada_usuario = input("Human: ")

while entrada_usuario.lower().strip() != "/stop":
    resposta_ia = f"AI: {entrada_usuario[:5]}"
    print(resposta_ia)

  novo_historico.append({"role": "human", "content": entrada_usuario})
  novo_historico.append({"role": "ai", "content": resposta_ia})


    entrada_usuario = input("Human: ")

    #Salva o historico novo
    with open("./modulo2/historico.txt", "a") as arquivo:
        for msg in novo_historico:
            role = msg.get("role")
            content = msg.get("content")
            arquivo.write(f"{role.capitalize()}: {content.capitalize()}\n")