filmes = [
{
"titulo": "Nostalghia", "ano": 1983,
"diretor": "Andrei Tarkovsky", "nota": 10
},
{
"titulo": "Táxi Driver", "ano": 1976,
"diretor": "Martin Scorsese", "nota": 9.2
},
{
"titulo": "Homem-Formiga", "ano": 2015,
"diretor": "Peyton Reed", "nota": 6.5
}
]

print ("Filmes favoritos do Gabriel:")

for filme in filmes:
    print(f"\nFilme: {filme['titulo']}")

    for chave, valor in filme.items():
        if chave != 'titulo':
            print(f"{chave.capitalize()}: {valor}")