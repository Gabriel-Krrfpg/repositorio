agenda = {
"João": "(11) 1111-1111",
"Maria": "(11) 2222-2222",
"Pedro": "(11) 3333-3333"
}

print("Agenda:")
print("-" * 25)
for nome, telefone in agenda.items():
    print(f"Nome: {nome}")
    print(f"Telefone: {telefone}")
    print("-" * 25)