from crud import BancoDados

BANCO = "escola.db"
TABELA = "alunos"

def buscar_por_matricula(banco, matricula):
    alunos = banco.ler(
        {
            "tabela": TABELA,
            "campos": {"todos": "*"},
            "condicoes": {"matricula": matricula},
        }
    )
    if len(alunos) == 0:
        return None
    return alunos[0]

def main():
    banco = BancoDados(BANCO)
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

    while True:
        print(
            """
    ===== TABELA ACADEMICA =====
    1 - Inserir aluno
    2 - Listar alunos
    3 - Alterar aluno
    4 - Deletar aluno
    5 - Sair
    """
        )

        opcao = int(input("Escolha uma opção: "))

        if opcao == 5:
            print("Encerrado!")
            break

        elif opcao == 1:
            matricula = int(input("Entre com sua  matrícula: "))
            nome = input("Entre com seu o nome: ")
            curso = input("Entre com seu curso: ")
            nota = float(input("Entre com a nota: "))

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
            print("Aluno cadastrado com sucesso!")

        elif opcao == 2:
            alunos = banco.ler({"tabela": TABELA, "campos": {"todos": "*"}})
            if len(alunos) == 0:
                print("Nenhum aluno cadastrado!")
            else:
                for aluno in alunos:
                    print(aluno)

        elif opcao == 3:
            matricula = int(input("Digite a matrícula do aluno: "))
            aluno = buscar_por_matricula(banco, matricula)

            if aluno is None:
                print("Aluno não encontrado!")
            else:
                print("Aluno encontrado:", aluno)

                nome = input("Entre com o novo nome: ")
                curso = input("Entre com o novo curso: ")
                nota = float(input("Entre com a nova nota: "))

                banco.alterar(
                    {
                        "tabela": TABELA,
                        "campos": {"nome": nome, "curso": curso, "nota": nota},
                        "id": aluno[0],
                    }
                )
                print("Aluno alterado com sucesso!")

        elif opcao == 4:
            matricula = int(input("Digite a matrícula do aluno: "))
            aluno = buscar_por_matricula(banco, matricula)

            if aluno is None:
                print("Aluno não encontrado!")
            else:
                banco.deletar({"tabela": TABELA, "id": aluno[0]})
                print("Aluno excluído com sucesso!")

        else:
            print("Opção inválida! Escolha as opções de 1 a 5.")

    banco.fechar()

if __name__ == "__main__":
    main()
