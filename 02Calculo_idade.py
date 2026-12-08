nome = input ("Digite seu nome: ")
ano_atual = int(input ("Digite o ano atual: "))
ano_nascimento = int(input ("Digite o ano do seu nascimento: "))
idade = ano_atual - ano_nascimento      
print ("Olá, " + nome + "! Espero que esteja bem! Voce nasceu em " + str(ano_nascimento) + " e atualmente estamos no ano de " + str(ano_atual) + ".")
print ("Portanto, voce tem " + str(idade) + " anos.")
