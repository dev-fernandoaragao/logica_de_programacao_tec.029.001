try:
    nome = input("Informe seu nome: ").strip().title()
    idade = int(input("Informe sua idade: "))
    altura = float(input("Informe sua altura: "))

    print(f"Nome: {nome}")
    print(f"Idade: {idade}")
    print(f"Altura: {altura}")
except Exception as e:
    print(f"Não foi possível verificar as informações. {e}.")