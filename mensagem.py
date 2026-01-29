import sqlite3
import pandas as pd

conn = sqlite3.connect("dados.db")
df = pd.read_sql_query("SELECT DISTINCT * FROM formulario", conn)
registros = df.to_dict(orient="records")


def gerar_mensagens():
    mensagens = []

    for r in registros:
        empr = r["empresa"]
        cepf = r["cpf"]
        clie = r["cliente"]
        com = r["compra"]
        datacompra = r["data_compra"]
        telef = r["telefone"]

        va = float(r["valor"])
        valorabatido = float(r["valor_abatido"])
        valordebito = va - valorabatido

        mensagens.extend([
            f"{empr} informa saldo pendente da compra {com}. Valor: {valordebito}",
            f"{empr}: {clie}, há valor em aberto no CPF {cepf}. Débito atual: {valordebito}",
            f"{clie}, identificamos pendência da compra {com}. Valor devido: {valordebito}",
            f"{clie}, sua compra de {datacompra} possui débito no valor de {valordebito}",
            f"{empr}: débito ativo referente à compra {com}. Valor: {valordebito}",
            f"{clie}, há pendência registrada no CPF {cepf}. Valor em aberto: {valordebito}",
            f"{empr} lembra pagamento pendente da compra {com}. Valor devido: {valordebito}",
            f"{clie}, consta saldo em aberto referente à compra {com} no valor de {valordebito}",
            f"{empr}: compra {com} possui débito ativo. Valor atual: {valordebito}",
            f"{clie}, favor verificar pendência de pagamento no valor de {valordebito}",
            f"{empr} informa débito da compra realizada em {datacompra}. Valor: {valordebito}",
            f"{clie}, pendência financeira identificada. Valor devido: {valordebito}",
            f"{empr}: saldo em aberto referente à compra {com}. Valor: {valordebito}",
            f"{clie}, pagamento pendente identificado pela {empr}. Valor: {valordebito}",
        ])
    return mensagens


print(gerar_mensagens())
conn.close()
