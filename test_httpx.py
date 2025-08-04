# test_httpx.py

import httpx

# Se o interpretador Python conhecer o httpx, esta linha vai funcionar.
# Vamos tentar imprimir a classe de erro para ver se ela existe.
try:
    print("A tentar aceder a httpx.HTTPStatusError...")
    error_class = httpx.HTTPStatusError
    print(f"SUCESSO! O interpretador encontrou a classe: {error_class}")
    print("\nIsto prova que o teu código está correto e o problema é no editor.")

except AttributeError:
    print("\nFALHA! O interpretador não encontrou 'HTTPStatusError' dentro de 'httpx'.")
    print("Isto é extremamente improvável se o httpx estiver instalado corretamente.")