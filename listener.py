import speech_recognition as sr
import keyboard
import text_to_speech

microphone = sr.Microphone()

recognizer = sr.Recognizer()

def listen(key="space"):
    print(f"Press {key} and wait for 2 seconds before giving a prompt to the AI to help it make a decision. Or say 'exit' to exit this program. Say 'copyright' if you need licensing information.")
    text_to_speech.say(f"Press {key} and wait for 2 seconds before giving a prompt to the AI to help it make a decision. Or say 'exit' to exit this program. Say 'copyright' if you need licensing information.")
    keyboard.wait(key)

    with microphone as source:
        print("Listening...")
        text_to_speech.say("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "The translator could not understand you."
    except sr.RequestError:
        return "There was an error with requesting."