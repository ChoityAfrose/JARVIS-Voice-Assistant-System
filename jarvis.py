import speech_recognition as sr
import pyttsx3 
import logging 
import os 
import datetime 
import wikipedia 
import webbrowser 
import random 
import subprocess 

# Logging configuration 
LOG_DIR = "logs"
LOG_FILE_NAME = "application.log"

os.makedirs(LOG_DIR, exist_ok=True)

log_path = os.path.join(LOG_DIR,LOG_FILE_NAME)

logging.basicConfig(
    filename=log_path,
    format = "[ %(asctime)s ] %(name)s - %(levelname)s - %(message)s",
    level= logging.INFO
)

# Activating voice from our system 
engine = pyttsx3.init("sapi5") 
engine.setProperty('rate', 170) # setting up new voice rate
engine.setProperty('volume',1.0) # setting up volume level  between 0 and 1

#Voice
voices = engine.getProperty('voices') # getting details of current voice
#print(voices[1].id)
engine.setProperty('voice', voices[1].id)   # Voices.index 1 for female

# This is speak function
def speak(text):
    """This function converts text to voice

    Args:
        text
    returns:
        voice
    Raises:
        KeyError: Raises an exception.   
    """
    engine.say(text)
    engine.runAndWait()

# This function recognize the speech and convert it to text 

def takeCommand():
    """This function takes command & recognize

    Returns:
        text as query
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something!")
        r.pause_threshold = 1
        audio = r.listen(source)
    
    try:
        print("Recognizing...") 
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        logging.info(e)
        print("Say that again please")
        return "None"
    
    return query

# greeting function
def greeting():
    hour = (datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning! How are you doing?")
    elif hour>=12 and hour<18:
        speak("Good Afternoon! How are you doing?")
    else:
        speak("Good Evening! How are you doing?")

    speak("I am Jarvis. Please tell me how may I help you today?")
# greeting Function call
greeting()

# Music Function
def play_music():
    music_dir = "G:\\CHOITY\\Inception BD\\Python Project\\JARVIS-Voice-Assistant-System\\music"  
    try:
        songs = os.listdir(music_dir)
        if songs:
            random_song = random.choice(songs)
            speak(f"Playing a random song sir: {random_song}")
            os.startfile(os.path.join(music_dir, random_song))
            logging.info(f"Playing music: {random_song}")
        else:
            speak("No music files found in your music directory.")
    except Exception:
        speak("Sorry, I could not find your music folder.")

while True:
    query = takeCommand().lower()
    print(query)
    
    # small talk
    if "your name" in query:
        speak("My name is Jarvis")
        logging.info("User asked for Assistant's name")

    elif "how are you" in query:
        speak("I am functioning at full capacity!")
        logging.info("User asked about assistant's well-being.")
    
    elif "who made you" in query:
        speak("I am created by Choity. She is assistant programmer at Bangabhaban. Interested in learning new skills and gaining knowledge.")
        logging.info("User asked about assistant's creator.")

    elif "thank you" in query:
        speak("You are welcome, Choity. If you need help with anything else, just let me know")
        logging.info("User expressed gratitude.")

    elif "time" in query:
        strTime = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"Sir the time is {strTime}")
        logging.info("User asked for Current time")

    # function/app in computer

    # Calculator
    elif "open calculator" in query or "calculator" in query:
        speak("Opening calculator")
        subprocess.Popen("calc.exe")
        logging.info("User requested to open Calculator.")

    # Notepad
    elif "notepad" in query:
        speak("opening notepad")
        subprocess.Popen("notepad.exe")
        logging.info("User requested to open notepad")

    # Command Prompt
    elif "open terminal" in query or "open cmd" in query:
        speak("Opening Command Prompt terminal")
        subprocess.Popen("cmd.exe")
        logging.info("User requested to open Command Prompt.")

    # Web browser

    # Calendar
    elif "open calendar" in query or "calendar" in query:
        speak("Opening Windows Calendar")
        webbrowser.open("https://calendar.google.com")
        logging.info("User requested to open Calendar.")

    # Google
    elif "open google" in query:
        speak("ok. please type here what do you want to read")
        webbrowser.open("google.com")
        logging.info("User requested to open Google.")

    # Facebook
    elif "open facebook" in query:
        speak("ok. opening facebook")
        webbrowser.open("facebook.com")
        logging.info("User requested to open Facebook.")

    # Github
    elif "open github" in query:
        speak("ok. opening github")
        webbrowser.open("github.com")
        logging.info("User requested to open GitHub.")

    
    # Wikipedia
    elif "wikipedia" in query:
        speak("Searching Wikipedia...")
        query = query.replace("wikipedia", "")
        results = wikipedia.summary(query, sentences=2)
        speak("According to Wikipedia")
        speak(results)
        logging.info("User requested information from Wikipedia.")

    # YouTube
    elif "youtube" in query:
        speak("Opening YouTube for you.")
        query = query.replace("youtube", "")
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
        logging.info("User requested to search on YouTube.")

        
    # Jokes
    elif "joke" in query:
        jokes = [
            "Why don't programmers like nature? Too many bugs.",
            "I told my computer I needed a break. It said no problem, it will go to sleep.",
            "Why do Java developers wear glasses? Because they don't C sharp."
        ]
        speak(random.choice(jokes))
        logging.info("User requested a joke.")

    elif "play music" in query or "music" in query:
        play_music()

    elif "exit" in query:
        speak("Thank you for your time. Have a great Day.")
        logging.info("User exited the program")
        exit()

    else:
        speak("I am sorry. I can't help you with that.")
        logging.info("User asked other question")