# tratamento de exceção
try:
    n1 = int(input("Informe um número inteiro; "))
    print(f"Número informado foi {n1}")
except Exception as e:
    print(f"Não foi possível verificar o número. {e}")