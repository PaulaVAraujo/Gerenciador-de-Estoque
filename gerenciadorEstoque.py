import json

def menu_principal():
   print("-" * 40)
   print("Menu Estoque".center(40))
   print("-" * 40)
   print("1 - Adicionar produto")
   print("2 - Remover produto")
   print("3 - Ver estoque")
   print("4 - Editar estoque")
   print("5 - Verificar reposição")
   print("0 - Sair")


def escolher_opcao():
 while True:
   menu_principal()
   try:
     opcao = int(input("Digite a opção que deseja: "))
     opcoes = {
       1: adicionar_produto,
       2: remover_produto,
       3: ver_estoque,
       4: editar_estoque,
       5: verificar_reposicao,
       0: exit
     }
     if opcao in opcoes:
       opcoes[opcao]()
   except ValueError:
     print("Erro ao inserir o valor, por favor digite apenas números.")



def carregar_estoque():
    try:
      with open('estoque.json', "r", encoding="UTF-8") as arquivo:
         return json.load(arquivo)
    except FileNotFoundError:
       return {}


def ver_estoque():
    dados = carregar_estoque()  
    if not dados:                
        print("O estoque está vazio!")
        return
    for categoria, produtos in dados.items():
        print(f"\n=== Categoria: {categoria} ===")
        for produto in produtos:           
            for chave, valor in produto.items():
                print(f"{chave}: {valor}")
            print("-" * 40) 

def salvar_estoque(dados):
    with open('estoque.json', "w", encoding="UTF-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)


def remover_produto():
   estoque = carregar_estoque()
   escolherOpcao = input("Deseja remover por categoria ou id?  ").lower()
   if escolherOpcao != "categoria" and escolherOpcao != "id":
     print("Opção inválida, tente novamente.")
     return
   elif escolherOpcao == "categoria":
      categoria = input("Qual categoria deseja remover?  ").lower()
      if categoria in estoque:
        del estoque[categoria]
        salvar_estoque(estoque)
        print(f"Categoria {categoria} removida com sucesso.")
      else:
        print("Categoria não encontrada.")
   elif escolherOpcao == "id":
      categoria = input("Qual categoria do produto que deseja remover?  ").lower()
      if categoria not in estoque:
          print("Categoria não encontrada.")
          return
      id_produto = int(input("Qual id do produto que deseja remover?  "))
      for produto in estoque[categoria]:
          if produto["id"] == id_produto:
            estoque[categoria].remove(produto)
            salvar_estoque(estoque)
            print(f"Produto com id {id_produto} removido com sucesso.")
            break
          else:
            print("Produto não encontrado.")
            return
    


      continuar = input("Deseja excluir outro produto? sim/não  ").lower()
      if continuar == "sim":
       remover_produto()
      else:
       return

     

def adicionar_produto():
       while True:
        categoria = input("Digite categoria do produto: ").lower()
        nome_produto = input("Nome do produto: ").lower()
        fornecedor_produto = input("Informe o fornecedor do produto: ").lower()
        try:
            data_entrega_produto = input("Data de entrega do produto: ")
            id_produto = int(input("ID do produto: "))
            estoque_minimo_produto = int(input("Informe o estoque mínimo no produto: "))  
            preco_custo_produto = float(input("Digite o preço custo do produto: "))
            preco_venda_produto = float(input("Digite o preço venda do produto: "))
            quantidade_produto = int(input("Quantidade do produto: "))

            novo_produto = {
                "id": id_produto,
                "categoria" : categoria,
                "nome_produto" : nome_produto,
                "quantidade_produto": quantidade_produto,
                "preco_custo_produto" : preco_custo_produto,
                "preco_venda_produto" : preco_venda_produto,
                "fornecedor_produto" : fornecedor_produto,
                "data_entrega_produto" : data_entrega_produto,
                "estoque_minimo_produto" : estoque_minimo_produto
            }
            dados = carregar_estoque()
            if categoria not in dados:
              dados[categoria] = []

            duplicado = False
            for produto in dados [categoria]:
              if id_produto == produto["id"]:
                print("Não foi possivel adicionar o produto, pois o id já existe.")
                duplicado = True
                break 

            if not duplicado: 
               dados[categoria].append(novo_produto)
               salvar_estoque(dados)
               print("Produto cadastrado com sucesso!", novo_produto["nome_produto"])
               print(novo_produto)
               break
              

        except ValueError:
            print("Valores inválidos.")


def editar_estoque():
  estoque = carregar_estoque()
  categoria = input("Qual categoria deseja editar?  ") 
  if categoria not in estoque:
      print("Categoria não encontrada!")
      return

  editar_produto_id = int(input("Qual id do produto deseja editar? "))
  produto = None
  for item in estoque[categoria]:
      if editar_produto_id == item["id"]:
       produto = item
       print(f"Produto encontrado {produto}")
       break
  if produto is None:
   print("Produto não encontrado!")
   return

  while True:

       escolha = input("Qual dessas opções deseja alterar?  ").lower().strip()     
       if escolha == "id":
       
         novo_valor = int(input("Digite o novo id: ").strip())
         id_existente = False
         for p in estoque[categoria]:
          if novo_valor == p["id"]:
           id_existente = True
         if id_existente:
          print("Esse id já existe nessa categoria, por favor escolha outro id!")
         else:
            produto["id"] = novo_valor
            print(produto)
            salvar_estoque(estoque)
            menu_principal()
 
              

            
       elif escolha == "nome produto":
         produto["nome_produto"] = input("Digite o novo nome do produto: ").lower().strip()
         print("Nome do produto atualizado com sucesso.\nPara editar a chave: nome_produto, 'nome produto'.")
         salvar_estoque(estoque)

       elif escolha == "quantidade produto":
        try:
         produto["quantidade_produto"] = int(input("Digite a nova quantidade do produto que deseja: ").strip())
         print("Quantidade do produto atualizada com sucesso.\nPara editar a chave: quantidade_produto, digite'quantidade produto'.")
         salvar_estoque(estoque)
        except ValueError:
         print("Erro: Digite um valor numérico válido.")
         
       

       elif escolha == "preco de custo":
        try:
         produto["preco_custo_produto"] = float(input("Digite o novo preço custo do produto: ").strip())
         print("Preço de custo do produto atualizado com sucesso.\nPara editar a chave: preco_custo_produto, digite 'preco de custo'.")
         salvar_estoque(estoque)
        except ValueError:
         print("Erro: Digite um valor numérico válido.")
         

       elif escolha == "preco venda":
        try:
         produto["preco_venda_produto"] = float(input("Digite o novo preço da venda do produto: ").strip())
         print("Preço de venda do produto atualizado com sucesso. \nPara editar a chave: preco_venda_produto, digite 'preco venda'.")
         salvar_estoque(estoque)
        except ValueError:
         print("Erro: Digite um valor numérico válido.")
         menu_principal()
        

       elif escolha == "fornecedor":
         produto["fornecedor_produto"] = input("Digite o novo fornecedor do produto: ").lower().strip()
         print("Fornecedor atualizado com sucesso. \nPara editar a chave: fornecedor_produto, digite 'fornecedor'.")
         salvar_estoque(estoque)
        

       elif escolha == "data entrega":
         produto["data_entrega_produto"] = input("Digite a nova data de entrega do produto: ").strip()
         print("Data de entrega atualizada com sucesso. \nPara editar a chave: data_entrega_produto, digite 'data entrega'.")
         salvar_estoque(estoque)

       elif escolha == "estoque minimo":
        try:
         produto["estoque_minimo_produto"] = int(input("Digite o novo estoque minimo que deseja: ").strip())
         print("Estoque mínimo atualizado com sucesso. \nPara editar a chave: estoque_minimo_produto, digite 'estoque minimo'.")
         salvar_estoque(estoque)
        except ValueError:
         print("Erro: Digite um valor numérico válido.")
       elif escolha == "sair":
         menu_principal()
       else:
         print("Opção inválida, tente novamente.")



def verificar_reposicao():     
 estoque = carregar_estoque()
 categoria = input("Qual categoria deseja ver o estoque?  ").lower()
 if categoria not in estoque:
   print("Categoria não encontrada!")
   return
 else:
  while True:
   for produto in estoque[categoria]:
    if produto["quantidade_produto"] < produto["estoque_minimo_produto"]:
      print(f"Atenção! Produto {produto['nome_produto']} está abaixo do estoque mínimo ({produto['quantidade_produto']}/{produto['estoque_minimo_produto']})")
      repor = input("Deseja repor o estoque? sim/nao ")
      if repor == "sim":
       try:
        quantidade_estoque_novo = int(input("Digite a quantidade que deseja: "))
        produto["quantidade_produto"] = quantidade_estoque_novo
        print("Estoque atualizado com sucesso!")
        salvar_estoque(estoque)
       except ValueError:
        print("Erro: Digite um valor numérico válido.")
      elif repor == "nao" or repor == "não":
        print("Estoque não alterado.")
        break
      else:
        print("Resposta inválida, tente novamente.")
    else:
     print("Estoque está cheio.")
     break

    estoque_minimo_novo = input("Deseja aumentar o estoque minimo da categoria? sim/nao  ").lower()
    if estoque_minimo_novo == "sim":
     try:
      categoria = input("Qual categoria que deseja alterar? ")
      id_do_produto = int(input("Digite o novo id: ").strip())
      for item in estoque[categoria]:
        id_do_produto == item["id"]
      aumentar_estoque_minimo = int(input("Digite a quantidade que deseja aumentar: "))
      produto["estoque_minimo_produto"] = aumentar_estoque_minimo
      print("Estoque mínimo atualizado.")
      print(produto)
      salvar_estoque(estoque)
     except ValueError:
      print("Erro: Digite um valor numérico válido.") 
    elif estoque_minimo_novo == "nao" or estoque_minimo_novo == "não":
      print("Estoque minimo não atualizado.")
      break
    else:
      print("Valores inválidos, tente novamente.")
   sair = input("Deseja sair? sim/nao  ").lower()
   if sair == "sim":
    break
   elif sair == "nao" or sair == "não":
    menu = input("Deseja ir para o menu? sim/nao ")
    if menu == "sim":
      break
    else:
      verificar_reposicao()
        

escolher_opcao()