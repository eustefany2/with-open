nome = input("digite o seu nome: ")
email = input("digite o seu email: ")

with open("pessoa.txt","a") as beraldo:
    beralto.write(nome + "|"+ email)