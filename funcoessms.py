import pywhatkit
import time
import pyautogui

import pandas as pd
from datetime import datetime, timedelta


def verificar_negativados(caminho_arquivo):
    dias_input = input(
        "Informe quantos dias de atraso deseja verificar "
        "(pressione Enter para usar 30 dias): "
    ).strip()

    if dias_input == "":
        dias_atraso = 30
    elif dias_input.isdigit():
        dias_atraso = int(dias_input)
    else:
        print("❌ Erro: informe apenas um número inteiro ou pressione Enter.")
        return []

    df = pd.read_excel(caminho_arquivo)

    df["Ultimo pagamento"] = pd.to_datetime(
        df["Ultimo pagamento"],
        format="%d/%m/%Y",
        errors="coerce"
    )

    hoje = datetime.now()
    limite = hoje - timedelta(days=dias_atraso)

    negativados = df[df["Ultimo pagamento"] < limite]

    if negativados.empty:
        print("Nenhuma pessoa negativada.")
        return []

    print(f"⚠️ Pessoas negativadas (atraso maior que {dias_atraso} dias):\n")

    for _, row in negativados.iterrows():
        dias = (hoje - row["Ultimo pagamento"]).days
        valor = (row["Valor"] - row["Valor pago"])
        print(
            f"- {row['Nome']} | objeto comprado:{row['Objeto']} | Último pagamento: {row['Ultimo pagamento'].date()} | {dias} dias em atraso | valor da "
            f"divida {valor:.2f}")

    return negativados


def enviar_mensagem_whatsapp():
    numero = input("Para qual numero enviar o relatorio?")
    mensagem = verificar_negativados("contatos.xlsx")
    espera_enter = 5
    print(mensagem)

    pywhatkit.open_web()

    time.sleep(15)

    pywhatkit.sendwhatmsg_instantly(
    phone_no=numero,
    message=mensagem,
    # wait_time=espera_conversa,
    # tab_close=False,
    # close_time=3
    )

    # print(f"⏳ Esperando {espera_enter}s antes de enviar a mensagem...")
    # time.sleep(espera_enter)

    #    print("📨 Enviando mensagem (Enter)...")
    #   pyautogui.press("enter")

    # print("✅ Mensagem enviada com sucesso!")


enviar_mensagem_whatsapp()
