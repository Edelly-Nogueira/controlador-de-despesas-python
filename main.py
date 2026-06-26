despesas = []

# Controla se o programa continua rodando
programa_ativo = True


# ==========================================
# MENU PRINCIPAL
# ==========================================

while programa_ativo:

    print("\n" + "=" * 40)
    print("      CONTROLADOR DE DESPESAS")
    print("=" * 40)

    print("1 - Adicionar despesa")
    print("2 - Listar despesas")
    print("3 - Mostrar resumo")
    print("4 - Excluir despesa")
    print("5 - Salvar e sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        nome_despesa = input("\nInforme o nome da despesa: ")
        valor_despesa = float(input("Informe o valor da despesa: R$ "))
        categoria_despesa = input("Informe a categoria da despesa: ")

        nova_despesa = {
            "nome": nome_despesa,
            "valor": valor_despesa,
            "categoria": categoria_despesa
        }

        despesas.append(nova_despesa)

        print("\nDespesa adicionada com sucesso!")

    elif opcao == "2":
        print("\n=== LISTA DE DESPESAS ===\n")

        for numero, despesa in enumerate(despesas, start=1):
            print(f"{numero}. {despesa['nome']} - R$ {despesa['valor']:.2f} - Categoria: {despesa['categoria']}")

    elif opcao == "3":
        total_despesas = 0
        maior_despesa = None
        quantidade_despesas = len(despesas)

        

        if quantidade_despesas == 0:
            print("\nNão há despesas registradas.")
       
        else:         
         for despesa in despesas:
             total_despesas += despesa["valor"]

        
         for despesa in despesas:
           
             if maior_despesa is None:
                maior_despesa = despesa

             elif despesa["valor"] > maior_despesa["valor"]:
                 maior_despesa = despesa

         media_despesas = total_despesas / quantidade_despesas

         print("\n=== RESUMO DAS DESPESAS ===\n")
        
         print(f"\nTotal de despesas: R$ {total_despesas:.2f}")
         print(f"\nQuantidade de despesas: {quantidade_despesas}")
         print(f"\nMaior despesa: {maior_despesa['nome']} - R$ {maior_despesa['valor']:.2f} - Categoria: {maior_despesa['categoria']}")
         print(f"\nMédia das despesas: R$ {media_despesas:.2f}")

    elif opcao == "4":
        print("\n=== EXCLUIR DESPESA ===\n")

        for numero, despesa in enumerate(despesas, start=1):
            print(f"{numero}. {despesa['nome']} - R$ {despesa['valor']:.2f} - Categoria: {despesa['categoria']}")

        escolha_despesa = int(input("\nDigite o número da despesa que deseja excluir: "))

        indice = escolha_despesa - 1
        despesas.pop(indice)

        print("\nDespesa excluída com sucesso!")

    elif opcao == "5":

        with open("despesas.txt", "w", encoding = "utf-8") as arquivo:
            for despesa in despesas:
                arquivo.write(
                    f"{despesa['nome']},{despesa['valor']},{despesa['categoria']}\n"
                    )
                
        programa_ativo = False
            
        print("\nDespesas salvas com sucesso em despesas.txt")
        print("\nPrograma encerrado.")