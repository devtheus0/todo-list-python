import json

# Função para salvar tarefas
def salvar_tarefas():
    with open('tarefas.json', 'w') as arquivo:
        json.dump(tarefas, arquivo, indent=4)

# Carregar tarefas do arquivo
try:
    with open('tarefas.json', 'r') as arquivo:
        tarefas = json.load(arquivo)
except:
    tarefas = []

# Loop principal
while True:
    print('\n=== TO-DO LIST ===')
    print('1. Adicionar tarefa')
    print('2. Listar tarefas')
    print('3. Concluir tarefa')
    print('4. Remover tarefa')
    print('5. Sair')

    opcao = input('Escolha uma opção: ')

    # Adicionar tarefa
    if opcao == '1':
        nome = input('Digite a tarefa: ')
        tarefa = {'nome': nome, 'concluida': False}
        tarefas.append(tarefa)
        salvar_tarefas()
        print('Tarefa adicionada!')

    # Listar tarefas
    elif opcao == '2':
        if len(tarefas) == 0:
            print('Nenhuma tarefa cadastrada!')
        else:
            print('\nTarefas:')
            for i, t in enumerate(tarefas, start=1):
                status = '✅' if t['concluida'] else '❌'
                print(f"{i}. {t['nome']} [{status}]")

    # Concluir tarefa
    elif opcao == '3':
        if len(tarefas) == 0:
            print('Nenhuma tarefa para concluir!')
            continue

        print('\nTarefas:')
        for i, t in enumerate(tarefas, start=1):
            status = '✅' if t['concluida'] else '❌'
            print(f"{i}. {t['nome']} [{status}]")

        try:
            numero = int(input('Digite o número da tarefa: '))
            if numero < 1 or numero > len(tarefas):
                print('Número inválido!')
            else:
                tarefas[numero - 1]['concluida'] = True
                salvar_tarefas()
                print('Tarefa concluída!')
        except ValueError:
            print('Digite um número válido!')

    # Remover tarefa
    elif opcao == '4':
        if len(tarefas) == 0:
            print('Nenhuma tarefa para remover!')
            continue

        print('\nTarefas:')
        for i, t in enumerate(tarefas, start=1):
            print(f"{i}. {t['nome']}")

        try:
            numero = int(input('Digite o número da tarefa: '))
            if numero < 1 or numero > len(tarefas):
                print('Número inválido!')
            else:
                tarefas.pop(numero - 1)
                salvar_tarefas()
                print('Tarefa removida!')
        except ValueError:
            print('Digite um número válido!')

    # Sair
    elif opcao == '5':
        print('Saindo do programa...')
        break

    else:
        print('Opção inválida!')
        