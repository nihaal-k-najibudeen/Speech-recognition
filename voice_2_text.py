
import speech_recognition as sr
def speech_txt():
    r = sr.Recognizer()
    while True:
        with sr.Microphone() as source:
            print("Speak............")
            audio = r.listen(source)
            try:
                text = r.recognize_google(audio)
                print("You said",text)

                if text.lower() == 'stop':
                    print("stopping")
                    break
            except:
                print("Did not hear anything")

start_speak = speech_txt()
start_speak