import os
import pygame
import speech_recognition as sr

from gtts import gTTS

recognizer = sr.Recognizer()


def ouvir():

    with sr.Microphone() as source:

        print("\n🎤 Fale alguma coisa...")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:

        texto = recognizer.recognize_google(
            audio,
            language="pt-BR"
        )

        print(f"\nVocê disse: {texto}")

        return texto

    except Exception:

        print("Não consegui entender.")

        return None


def falar(texto):

    os.makedirs("audio", exist_ok=True)

    tts = gTTS(
        text=texto,
        lang="pt"
    )

    tts.save("audio/resposta.mp3")

    pygame.mixer.init()

    pygame.mixer.music.load("audio/resposta.mp3")

    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        pass