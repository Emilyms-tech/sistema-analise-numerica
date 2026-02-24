def mostrar_menu():
    print("===== SISTEMA DE ANÁLISE =====")
    print("1 - Adicionar número")
    print("2 - Mostrar relatório")
    print("3 - Limpar lista")
    print("4 - Sair")

def analisar_lista(lista):
  if len(lista) == 0:
    return None
  
  soma = 0
  maior = lista[0]
  menor = lista[0]

  for i in lista:
    soma += i
    if i > maior:
      maior = i
    if i < menor:
      menor = i
    
  media = soma/len(lista)  
  return maior, menor, media


def main():
  lista = []
  while True:
    mostrar_menu()
    opcao = (input("Digite a opção desejada: "))
    
    if opcao == "1":
      while True:
        try: 
          num = int(input("Digite o número a ser adicionado a lista: "))
          lista.append(num)
          print("Número adicionado com sucesso!")

          break

        except ValueError:
          print ("Digite novamente!")
        
    elif opcao == "2":
      resultado = analisar_lista(lista)
      if resultado is None:
        print("Lista vazia!")
      else:
        maior, menor, media = resultado
        print("==========RELATÓRIO==========")
        print("Quantidade:", len(lista))
        print("Maior:", maior)
        print("Menor:", menor)
        print("Média:", media)

    elif opcao == "3":
      lista.clear()
      print("Lista limpa!")

    elif opcao == "4":
      break
      
    else:  
      print("Opção inválida")

main()

