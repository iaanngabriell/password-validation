import pytest
from validation import ValidarSenha

def test_senha_correta():
   
    validador = ValidarSenha("Forte@1234", "joao", "15051995", "joao@email.com")
    
    resultado, mensagem = validador.validar()
    
    assert resultado == True
    assert mensagem == "Senha válida."

def test_senha_curta():
    validador = ValidarSenha('A@123', 'joao','15051995', 'joao@gmil.com')

    resultado, mensagem = validador.validar()

    assert resultado == False
    assert mensagem == 'Erro: A senha deve conter 8 ou mais caracteres.'

def test_senha_numero():
    validador = ValidarSenha('Forte@Arroz', 'joao','15051995', 'joao@gmil.com')

    resultado, mensagem = validador.validar()

    assert resultado == False
    assert mensagem == 'Erro: A senha deve conter no mínimo 2 números.'

def test_senha_maisculo():
    validador = ValidarSenha('forte@123', 'joao','15051995', 'joao@gmil.com')

    resultado, mensagem = validador.validar()

    assert resultado == False
    assert mensagem == 'Erro: A senha deve conter no mínimo 1 letra maiúscula.'

def test_senha_minusculo():
    validador = ValidarSenha('FORTE@123', 'joao','15051995', 'joao@gmil.com')

    resultado, mensagem = validador.validar()

    assert resultado == False
    assert mensagem == 'Erro: A senha deve conter no mínimo 1 letra minúscula.'

def test_senha_especial():
    validador = ValidarSenha('Forte0123', 'joao','15051995', 'joao@gmil.com')

    resultado, mensagem = validador.validar()

    assert resultado == False
    assert mensagem == 'Erro: A senha deve conter no mínimo 1 caracter especial.'

def test_senha_nome():
    validador = ValidarSenha('Joao@123', 'joao','15051995', 'joao@gmil.com')

    resultado, mensagem = validador.validar()

    assert resultado == False
    assert mensagem == 'Erro: A senha não pode conter o nome do usuário.'

def test_senha_data():
    validador = ValidarSenha('Forte@15051995', 'joao','15051995', 'joao@gmil.com')

    resultado, mensagem = validador.validar()

    assert resultado == False
    assert mensagem == 'Erro: A senha não pode conter a data de nascimento.'