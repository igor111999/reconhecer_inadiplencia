from tlgsat import database


class Formulario:
    @staticmethod
    def criar(dados):
        db = database.get_db()
        cursor = db.cursor()

        cursor.execute("""
            INSERT INTO formulario (empresa, cpf, cliente, compra, telefone, data_compra, valor, valor_abatido)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (dados["empresa"], dados["cpf"], dados["cliente"], dados['compra'], dados['telefone'], dados['data_compra'], dados["valor"], dados['valor_abatido']))

        db.commit()
        db.close()

    @staticmethod
    def listar():
        db = database.get_db()
        cursor = db.cursor()

        cursor.execute("SELECT nome, idade, cidade FROM formulario")
        dados = cursor.fetchall()

        db.close()
        return dados
