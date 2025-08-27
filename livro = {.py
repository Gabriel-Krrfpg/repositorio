livro = {
"titulo": "Python",
"autor": "Gabriel",
"ano": 2025
}

print("\nInformações do Livro:")
for chave, valor in livro.items():
    print(f"{chave.capitalize()}: {valor}")
