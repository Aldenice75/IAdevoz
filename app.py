import speech_recognition as sr

from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME


# ==============================
# Configuração da Groq
# ==============================

client = Groq(
    api_key=GROQ_API_KEY
)


# ==============================
# Configuração da voz
# ==============================

def falar(texto):
    print(f"\n🤖 Assistente: {texto}")

    try:
        import pyttsx3

        engine = pyttsx3.init()

        engine.setProperty("rate", 170)

        # Remove caracteres que podem atrapalhar a fala
        texto_limpo = texto.replace("*", "")
        texto_limpo = texto_limpo.replace("#", "")
        texto_limpo = texto_limpo.replace("`", "")
        texto_limpo = texto_limpo.replace("_", "")

        engine.say(texto_limpo)

        engine.runAndWait()

        engine.stop()

    except Exception as erro:
        print("Erro na voz:", erro)


# ==============================
# Perguntar para a IA
# ==============================

def perguntar_ia(pergunta):

    resposta = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "Você é um assistente virtual inteligente, educado e objetivo."
            },
            {
                "role": "user",
                "content": pergunta
            }
        ]
    )

    return resposta.choices[0].message.content


# ==============================
# Capturar voz
# ==============================

def ouvir():

    reconhecedor = sr.Recognizer()

    with sr.Microphone() as fonte:

        print("\n🎤 Fale alguma coisa...")

        reconhecedor.adjust_for_ambient_noise(fonte)

        audio = reconhecedor.listen(fonte)


    try:
        texto = reconhecedor.recognize_google(
            audio,
            language="pt-BR"
        )

        print(f"\nVocê disse: {texto}")

        return texto.lower()


    except sr.UnknownValueError:
        print("Não consegui entender.")
        return ""


    except sr.RequestError:
        print("Erro no serviço de reconhecimento de voz.")
        return ""


# ==============================
# Programa principal
# ==============================

print("=" * 50)
print("🤖 Assistente Virtual Inteligente")
print("Diga 'encerrar assistente' para finalizar.")
print("=" * 50)


while True:

    comando = ouvir()


    if not comando:
        continue


    if "encerrar assistente" in comando:
        falar("Encerrando o assistente. Até logo!")
        break


    try:

        resposta = perguntar_ia(comando)

        falar(resposta)


    except Exception as erro:

        print("\nErro:")
        print(erro)