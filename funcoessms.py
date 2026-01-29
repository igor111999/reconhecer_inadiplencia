import pywhatkit
from mensagem import gerar_mensagens
import smtplib


'''numero = '+5533988482686'
message = "Olá, esta é uma mensagem enviada instantaneamente com PyWhatKit!"

try:
    pywhatkit.sendwhatmsg_instantly(numero, message)
    print("Mensagem enviada com sucesso!")
except Exception as e:
    print(f"Ocorreu um erro: {e}")

'''


def gmail():
    import smtplib
    from email.mime.text import MIMEText

    EMAIL = "igoropeixinho@gmail.com"
    APP_PASSWORD = "agvr wpyt mccx yihf".replace(" ", "")

    msg = MIMEText("jilooo")
    msg["Subject"] = "Teste SMTP"
    msg["From"] = EMAIL
    msg["To"] = "anaclaraamador06@gmail.com"

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL, APP_PASSWORD)
        server.send_message(msg)

    print("Email enviado!")


'''
def sms():

    import telnyx

    telnyx.api_key = "SUA_API_KEY"
    PROFILE_ID = "SEU_MESSAGING_PROFILE_ID"

    def enviar_sms(numero, mensagem):
        return telnyx.Message.create(
            messaging_profile_id=PROFILE_ID,
            to=numero,
            text=mensagem
        )

    enviar_sms("+5511999999999", "Seu código é 123456")
'''
