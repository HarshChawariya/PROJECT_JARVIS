import speech_recognition as sr
import webbrowser
import pyttsx3
import os
import wikipedia
# Initialize recognizer and TTS engine once
recognizer = sr.Recognizer()

# Speak function
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# Process Command function
def processCommand(command):
    command = command.lower()
    if "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")
        
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open chat gpt" in command:
        webbrowser.open("https://www.chatgpt.com")
        speak("Opening chatGPT")

    elif "wikipedia" in command:
        try:
            query = command.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            speak(results)
        except Exception:
            speak("Sorry, I couldn't fetch information from Wikipedia.")


    elif "open vs code" in command:
        try:
            VScode_path = r"C:\Users\Harsh chawariya\AppData\Local\Programs\Microsoft VS Code\Code.exe"
            os.startfile(VScode_path)  # way to open VScode
            speak("Opening VScode")
        except Exception as e:
            speak("Sorry, I couldn't open VS code")
            print("Error:", e)

    # --- CLOSE APPS/WEBSITES ---
    elif "close google" in command:
        os.system("taskkill /f /im chrome.exe")
        speak("Closing Google")

    elif "close chat gpt" in command:
        os.system("taskkill /f /im chrome.exe")
        speak("Closing ChatGPT")

    elif "close VS code" in command:
        os.system("taskkill /f /im Microsoft VS Code\Code.exe")
        speak("Closing IntelliJ IDEA")

    # EXIT VOICE ASSISTANT
    elif "stop listening" in command or "exit" in command:
        speak("Okay Harsh, stopping now. Goodbye!")
        print("Jarvis stopped listening.")
        exit()   # program exit

    else:
        speak("Sorry, I didn't understand the command.")

if __name__ == "__main__":
    speak("Jarvis initializing....")

    while True:
        try:
            with sr.Microphone() as source:
          
                print("Listening for wake word...")
                audio = recognizer.listen(source)

            print("Recognizing...")
            word = recognizer.recognize_google(audio)
            print("Heard:", word)
            word = word.lower()
            if word == "jarvis":
                speak("Haa bhai")
                print("Wake word detected!")

                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis is Listening for command...")
                    audio = recognizer.listen(source)

                command = recognizer.recognize_google(audio)
                print("Command:", command)
                speak("ok")
                processCommand(command)

            elif word == "exit":
             speak("Goodbye, harsh. jarvis is shutting down.")
             break    

        except Exception as e:
            print("Error:", e)
            continue

