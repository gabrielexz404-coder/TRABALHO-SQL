from crud import BancoDados

BANCO = "escola.db"
TABELA = "alunos"

INTEGRAR_ALUNOS = []

def criar_estrutura(banco):
    banco.criar_banco()
    banco.criar_tabela(
        {
            "tabela": TABELA,
            "campos": {
                "matricula": "INTEGER",
                "nome": "TEXT",
                "curso": "TEXT",
                "nota": "REAL",
            },
        }
    )

def carregar_alunos_iniciais(banco):
    alunos = banco.ler({"tabela": TABELA, "campos": {"todos": "*"}})
    if alunos:
        return
    for aluno in INTEGRAR_ALUNOS:
        banco.inserir({"tabela": TABELA, "campos": aluno})

def mostrar_situacao(aluno):
    id_, matricula, nome, curso, nota = aluno
    print("--------------------")
    print(f"Matrícula: {matricula}")
    print(f"Nome: {nome}")
    print(f"Curso: {curso}")
    print(f"Nota: {nota}")

while True:
    banco = BancoDados(BANCO)
    criar_estrutura(banco)
    carregar_alunos_iniciais(banco)

    print(
        """
    ===== SISTEMA ACADÊMICO =====
    1 - Cadastrar aluno
    2 - Listar alunos
    3 - Buscar aluno
    4 - Exibir estatísticas
    5 - Sair
    """
    )

    opcao = int(input("Escolha uma opção: "))

    if opcao == 5:
        print("FINALIZADO!")
        banco.fechar()
        break

    elif opcao == 1:
        matricula = int(input("Entre com sua matrícula: "))

        nome = input("Entre com seu o nome: ")
        curso = input("Entre com seu curso: ")
        nota = float(input("Entre coma nota: "))

        banco.inserir(
            {
                "tabela": TABELA,
                "campos": {
                    "matricula": matricula,
                    "nome": nome,
                    "curso": curso,
                    "nota": nota,
                },
            }
        )

        print("CADASTRO CONCLUIDO COM SUCESSO!")

    elif opcao == 2:
        alunos = banco.ler({"tabela": TABELA, "campos": {"todos": "*"}})
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado!")
        else:
            for aluno in alunos:
                mostrar_situacao(aluno)

    elif opcao == 3:
        matricula = int(input("Digite a matrícula para busca: "))

        alunos = banco.ler(
            {
                "tabela": TABELA,
                "campos": {"todos": "*"},
                "condicoes": {"matricula": matricula},
            }
        )

        if len(alunos) == 0:
            print("Aluno não encontrado!")
        else:
            for aluno in alunos:
                print("Aluno encontrado!")
                mostrar_situacao(aluno)

    elif opcao == 4:
        alunos = banco.ler({"tabela": TABELA, "campos": {"todos": "*"}})
        if len(alunos) == 0:
            print("Não existem alunos para calcular estatísticas!")
        else:
            lista = []

            for aluno in alunos:
                lista.append(aluno[4])

            print("Quantidade de alunos:", len(lista))
            print(f"Média das notas: {sum(lista) / len(lista):.2f}")
            print("Maior nota:", max(lista))
            print("Menor nota:", min(lista))

    else:
        print("Opções inválida!")

    banco.fechar()
