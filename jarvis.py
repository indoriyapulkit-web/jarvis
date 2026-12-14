import speech_recognition as sr
import  webbrowser
import pyttsx3 
import time 
import music
import wikipedia

r = sr.Recognizer()
r.pause_threshold = 1
engine = pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    engine = pyttsx3.init(driverName="sapi5")
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()
    
def processcommand(command):
    if "open youtube" in command.lower():
        speak("opening youtube")
        webbrowser.open("https://www.youtube.com/")

    elif "open google" in command.lower():
        speak("opening google")
        webbrowser.open("https://www.google.com/")

    elif "open facebook" in command.lower():
        speak("opening facebook")
        webbrowser.open("https://www.facebook.com/")

    elif "open twitter" in command.lower():
        speak("opening twitter")
        webbrowser.open("https://www.twitter.com/")
    elif "play" in command.lower():
        song=command.lower().split(" ")[1]
        webbrowser.open(music.music_links[song])
    elif "add" in command.lower():
        speak("tell numberes")
        time.sleep(2)
        with sr.Microphone() as source:
            print("listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            time.sleep(1)
            audio = r.listen(source,timeout=5,phrase_time_limit=5)
        numbers = r.recognize_google(audio)
        num1,num2 = numbers.split(" ")
        result = int(num1)+int(num2)
        speak(f"the result is {result}")
    elif "subtract" in command.lower():
        speak("tell numberes")
        time.sleep(2)
        with sr.Microphone() as source:
            print("listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            time.sleep(1)
            audio = r.listen(source,timeout=5,phrase_time_limit=5)
        numbers = r.recognize_google(audio)
        num1,num2 = numbers.split(" ")
        result = int(num1)-int(num2)
        speak(f"the result is {result}")
    elif "multiply" in command.lower():
        speak("tell numberes")
        time.sleep(2)
        with sr.Microphone() as source:
            print("listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            time.sleep(1)
            audio = r.listen(source,timeout=5,phrase_time_limit=5)
        numbers = r.recognize_google(audio)
        num1,num2 = numbers.split(" ")
        result = int(num1)*int(num2)
        speak(f"the result is {result}")    
    elif "divide" in command.lower():
        speak("tell numberes")
        time.sleep(2)
        with sr.Microphone() as source:
            print("listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            time.sleep(1)
            audio = r.listen(source,timeout=5,phrase_time_limit=5)
        numbers = r.recognize_google(audio)
        num1,num2 = numbers.split(" ")
        result = int(num1)/int(num2)
        speak(f"the result is {result}")
    elif "search on google" in command.lower():
        speak("what do you want to search for?")
        time.sleep(2)
        with sr.Microphone() as source:
            print("listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            time.sleep(1)
            audio = r.listen(source,timeout=5,phrase_time_limit=5)
        query = r.recognize_google(audio)
        webbrowser.open(f"https://www.google.com/search?q={query}")
        try:
            # Get top wikipedia summary
            result = wikipedia.summary(query, sentences=1)

            speak(result)

        except:
            speak("Sorry, I could not find information.")       







if __name__ == "__main__":
    speak("   Initaializing Jarvis.....")


    while True:
    
        # obtain audio from the microphone
        # recognize speech using google speech recognition
        try:
            with sr.Microphone() as source:
                print("listening...")
                r.adjust_for_ambient_noise(source, duration=1)
                time.sleep(1)
                audio = r.listen(source,timeout=2,phrase_time_limit=2)
            word = r.recognize_google(audio)
            
            if "jarvis" in word.lower():
                
                speak("yes sir, how may i help you?")
                
                
                time.sleep(2)
                with sr.Microphone() as source:
                    print("listening...")
                    r.adjust_for_ambient_noise(source, duration=1)
                    time.sleep(1)
                    audio = r.listen(source,timeout=5,phrase_time_limit=5)
                command = r.recognize_google(audio)

                processcommand(command)



        except sr.UnknownValueError:
            print("jarvis could not understand audio")
        except sr.RequestError as e:
            print("jarvis error; {0}".format(e))
        except sr.WaitTimeoutError:
            print("No speech detected")
