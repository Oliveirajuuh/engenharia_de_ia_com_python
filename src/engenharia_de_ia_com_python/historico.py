"""Leitura e gravação do histórico de mensagens."""

from pathlib import Path

_ROLES = {"human": "Human", "ai": "AI"}


def formatar_role(role: str) -> str:
    return _ROLES.get(role.lower(), role.capitalize())


def carregar(caminho: Path) -> list[dict[str, str]]:
    if not caminho.exists():
        return []

    mensagens = []
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        if ": " not in linha:
            continue
        role, content = linha.split(": ", 1)
        mensagens.append({"role": role.lower(), "content": content})
    return mensagens


def salvar(caminho: Path, mensagens: list[dict[str, str]]) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    prefixo = ""
    if caminho.exists() and caminho.stat().st_size > 0:
        with caminho.open("rb") as arquivo:
            arquivo.seek(-1, 2)
            if arquivo.read(1) != b"\n":
                prefixo = "\n"

    with caminho.open("a", encoding="utf-8") as arquivo:
        if prefixo:
            arquivo.write(prefixo)
        for msg in mensagens:
            role = formatar_role(msg["role"])
            arquivo.write(f"{role}: {msg['content']}\n")
