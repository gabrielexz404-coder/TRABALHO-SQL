import re
import sqlite3


class BancoDados:
    def __init__(self, nome_banco="banco.db"):
        self.nome_banco = nome_banco
        self.conexao = None
        self.cursor = None

    def criar_banco(self, nome_banco=None):
        if nome_banco:
            self.nome_banco = nome_banco
        self.conexao = sqlite3.connect(self.nome_banco)
        self.cursor = self.conexao.cursor()
        return self.conexao

    def fechar(self):
        if self.cursor:
            self.cursor.close()
        if self.conexao:
            self.conexao.close()
        self.cursor = None
        self.conexao = None

    def __enter__(self):
        self.criar_banco()
        return self

    def __exit__(self, tipo, valor, traceback):
        self.fechar()

    @staticmethod
    def _validar_nome(nome):
        if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", nome):
            raise ValueError(f"Nome inválido para tabela/coluna: {nome!r}")
        return nome

    def _garantir_conexao(self):
        if self.conexao is None:
            self.criar_banco()

    def criar_tabela(self, dados):
        self._garantir_conexao()
        tabela = self._validar_nome(dados["tabela"])
        campos = dados["campos"]

        definicoes = ", ".join(
            f"{self._validar_nome(campo)} {tipo}"
            for campo, tipo in campos.items()
        )
        sql = (
            f"CREATE TABLE IF NOT EXISTS {tabela} "
            f"(id INTEGER PRIMARY KEY AUTOINCREMENT, {definicoes})"
        )
        self.cursor.execute(sql)
        self.conexao.commit()

    def inserir(self, dados):
        self._garantir_conexao()
        tabela = self._validar_nome(dados["tabela"])
        campos = dados["campos"]

        colunas = ", ".join(self._validar_nome(c) for c in campos)
        marcadores = ", ".join("?" for _ in campos)
        valores = tuple(campos.values())

        sql = f"INSERT INTO {tabela} ({colunas}) VALUES ({marcadores})"
        self.cursor.execute(sql, valores)
        self.conexao.commit()
        return self.cursor.lastrowid

    def ler(self, dados):
        self._garantir_conexao()
        tabela = self._validar_nome(dados["tabela"])
        campos = dados.get("campos", {"todos": "*"})

        if "todos" in campos:
            colunas = "*"
        else:
            colunas = ", ".join(self._validar_nome(c) for c in campos)

        sql = f"SELECT {colunas} FROM {tabela}"
        valores = []

        if "id" in dados:
            sql += " WHERE id = ?"
            valores.append(dados["id"])
        elif "condicoes" in dados:
            condicoes = dados["condicoes"]
            filtros = " AND ".join(
                f"{self._validar_nome(c)} = ?" for c in condicoes
            )
            sql += f" WHERE {filtros}"
            valores.extend(condicoes.values())

        self.cursor.execute(sql, valores)
        return self.cursor.fetchall()

    def alterar(self, dados):
        self._garantir_conexao()
        tabela = self._validar_nome(dados["tabela"])
        campos = dados["campos"]

        atribuicoes = ", ".join(
            f"{self._validar_nome(c)} = ?" for c in campos
        )
        valores = list(campos.values())
        valores.append(dados["id"])

        sql = f"UPDATE {tabela} SET {atribuicoes} WHERE id = ?"
        self.cursor.execute(sql, valores)
        self.conexao.commit()
        return self.cursor.rowcount

    def deletar(self, dados):
        self._garantir_conexao()
        tabela = self._validar_nome(dados["tabela"])

        sql = f"DELETE FROM {tabela} WHERE id = ?"
        self.cursor.execute(sql, (dados["id"],))
        self.conexao.commit()
        return self.cursor.rowcount
