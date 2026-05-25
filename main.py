

print("=" * 45)
print("   SISTEMA DE CADASTRO DE FUNCIONÁRIOS")
print("=" * 45)

for i in range(1, 6):
    print(f"\n👤 Cadastrando Funcionário {i} de 5")
    print("-" * 35)

    senha_valida = False

    while not senha_valida:
        senha = input("Digite a senha: ")
        confirmacao = input("Confirme a senha: ")

        if len(senha) < 6:
            print("❌ Erro: a senha deve ter no mínimo 6 caracteres.\n")
        elif senha != confirmacao:
            print("❌ Erro: as senhas não coincidem.\n")
        else:
            senha_valida = True
            print(f"✅ Senha do Funcionário {i} cadastrada com sucesso!")

print("\n" + "=" * 45)
print("✅ Todos os 5 funcionários foram cadastrados!")
print("=" * 45)

