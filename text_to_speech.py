import win32com.client as wincl

def say(text):
    speaker = wincl.Dispatch("SAPI.SpVoice")

    speaker.Speak(text)