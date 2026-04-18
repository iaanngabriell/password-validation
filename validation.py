

class ValidarSenha():
    def __init__(self, senha, usuario, data_nascimento, email):
        self.senha = senha
        self.usuario = usuario
        self.data_nascimento = data_nascimento
        self.email = email

    def validar(self):
        if len(self.senha) < 8:
            return False, "Erro: A senha deve conter 8 ou mais caracteres."
        
        qtd_numero = 0
        qtd_maisculo = 0
        qtd_minusculo = 0
        qtd_caractere_esp = 0
        
        for i in self.senha:
            if i.isdigit():
                qtd_numero = qtd_numero +1
            if i.isupper():
                qtd_maisculo = qtd_maisculo +1
            if i.islower(): 
                qtd_minusculo = qtd_minusculo +1  
            if not i.isalnum():
                qtd_caractere_esp = qtd_caractere_esp +1  
            
        if qtd_numero < 2:
            return False, "Erro: A senha deve conter no mínimo 2 números."
        
        if qtd_maisculo < 1:
            return False, "Erro: A senha deve conter no mínimo 1 letra maiúscula."
        
        if qtd_minusculo <1:
            return False, "Erro: A senha deve conter no mínimo 1 letra minúscula."
        
        if qtd_caractere_esp < 1:
            return False, "Erro: A senha deve conter no mínimo 1 caracter especial."

        if self.usuario.lower() in self.senha.lower():
            return False, "Erro: A senha não pode conter o nome do usuário."
        
        if str(self.data_nascimento) in self.senha:
            return False, "Erro: A senha não pode conter a data de nascimento."
        
        return True, "Senha válida."