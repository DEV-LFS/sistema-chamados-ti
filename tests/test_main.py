import pytest

import main


@pytest.fixture
def criar_chamado_teste(tmp_path, monkeypatch):
    banco_teste = tmp_path / "terminal_teste.db"

    monkeypatch.setattr(
        main,
        "CAMINHO_BANCO",
        banco_teste
    )

    main.criar_tabela()

    def criar_chamado(status: str) -> int:
        with main.conectar_banco() as conexao:
            cursor = conexao.execute(
                """
                INSERT INTO chamados (
                    titulo,
                    descricao,
                    categoria,
                    prioridade,
                    status
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    "Chamado de teste",
                    "Descrição de teste.",
                    "Hardware",
                    "Alta",
                    status
                )
            )

            id_chamado = cursor.lastrowid

            assert id_chamado is not None

        return id_chamado

    return criar_chamado


def simular_atualizacao(
    monkeypatch,
    id_chamado: int,
    opcao: str
):
    entradas = iter([
        str(id_chamado),
        opcao
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(entradas)
    )

    main.atualizar_status()


def consultar_status(id_chamado: int):
    with main.conectar_banco() as conexao:
        chamado = conexao.execute(
            """
            SELECT status
            FROM chamados
            WHERE id = ?
            """,
            (id_chamado,)
        ).fetchone()

    if chamado is None:
        return None

    return chamado["status"]


def test_terminal_impede_reabertura(
    criar_chamado_teste,
    monkeypatch,
    capsys
):
    id_chamado = criar_chamado_teste("Fechado")

    simular_atualizacao(
        monkeypatch,
        id_chamado,
        "1"
    )

    saida = capsys.readouterr().out

    assert "transição de status não permitida" in saida
    assert consultar_status(id_chamado) == "Fechado"


def test_terminal_permite_transicao_valida(
    criar_chamado_teste,
    monkeypatch,
    capsys
):
    id_chamado = criar_chamado_teste("Aberto")

    simular_atualizacao(
        monkeypatch,
        id_chamado,
        "2"
    )

    saida = capsys.readouterr().out

    assert saida.count("atualizado para 'Em andamento'") == 1
    assert consultar_status(id_chamado) == "Em andamento"


def test_terminal_impede_salto_de_status(
    criar_chamado_teste,
    monkeypatch,
    capsys
):
    id_chamado = criar_chamado_teste("Aberto")

    simular_atualizacao(
        monkeypatch,
        id_chamado,
        "4"
    )

    saida = capsys.readouterr().out

    assert "transição de status não permitida" in saida
    assert consultar_status(id_chamado) == "Aberto"


# Etapa 16A - Entradas inválidas

@pytest.mark.parametrize(
    "entrada, mensagem",
    [
        ("abc", "Erro: informe um ID numérico."),
        ("   ", "Erro: informe um ID numérico."),
        ("0", "Erro: o ID precisa ser maior que zero."),
        ("-1", "Erro: o ID precisa ser maior que zero."),
        ("999", "Chamado com ID 999 não encontrado."),
    ],
)
def test_terminal_rejeita_id(
    criar_chamado_teste, monkeypatch, capsys, entrada, mensagem
):
    id_chamado = criar_chamado_teste("Aberto")
    entradas = iter([entrada])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))

    main.atualizar_status()
    saida = capsys.readouterr().out

    assert mensagem in saida
    assert "atualizado para" not in saida
    assert consultar_status(id_chamado) == "Aberto"


@pytest.mark.parametrize("opcao", ["", "0", "5", "abc"])
def test_terminal_rejeita_opcao_invalida(
    criar_chamado_teste, monkeypatch, capsys, opcao
):
    id_chamado = criar_chamado_teste("Em andamento")

    simular_atualizacao(monkeypatch, id_chamado, opcao)
    saida = capsys.readouterr().out

    assert "Opção de status inválida." in saida
    assert "atualizado para" not in saida
    assert consultar_status(id_chamado) == "Em andamento"


# Etapa 16B - Demais combinações de status

@pytest.mark.parametrize(
    "inicial, opcao, esperado",
    [
        ("Em andamento", "3", "Resolvido"),
        ("Resolvido", "4", "Fechado"),
        ("Aberto", "1", "Aberto"),
        ("Em andamento", "2", "Em andamento"),
        ("Resolvido", "3", "Resolvido"),
        ("Fechado", "4", "Fechado"),
    ],
)
def test_terminal_permite_avanco_ou_repeticao(
    criar_chamado_teste, monkeypatch, capsys, inicial, opcao, esperado
):
    id_chamado = criar_chamado_teste(inicial)

    simular_atualizacao(monkeypatch, id_chamado, opcao)
    saida = capsys.readouterr().out

    assert saida.count(f"atualizado para '{esperado}'") == 1
    assert consultar_status(id_chamado) == esperado


@pytest.mark.parametrize(
    "inicial, opcao",
    [
        ("Aberto", "3"),
        ("Em andamento", "1"),
        ("Em andamento", "4"),
        ("Resolvido", "1"),
        ("Resolvido", "2"),
        ("Fechado", "2"),
        ("Fechado", "3"),
    ],
)
def test_terminal_rejeita_transicao_proibida(
    criar_chamado_teste, monkeypatch, capsys, inicial, opcao
):
    id_chamado = criar_chamado_teste(inicial)

    simular_atualizacao(monkeypatch, id_chamado, opcao)
    saida = capsys.readouterr().out

    assert "transição de status não permitida" in saida
    assert "atualizado para" not in saida
    assert consultar_status(id_chamado) == inicial