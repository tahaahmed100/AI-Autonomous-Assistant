import datetime
import os
import sys
import webbrowser
import psutil
import pyjokes
import pyttsx3

# Voice Engine Configuration - Fast Initialization
try:
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty("voices")
    if voices:
        engine.setProperty("voice", voices[0].id)  # Male voice
    engine.setProperty("rate", 170)  # Moderate speed for clear audio
except Exception:
    engine = None

def speak(audio):
    """Function to make Jarvis speak text output and print it simultaneously."""
    print(f"Jarvis: {audio}")
    if engine:
        try:
            engine.say(audio)
            engine.runAndWait()
        except Exception:
            pass

def wish_me():
    """Dynamic temporal tracking for time-based greetings with forced screen print."""
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        greeting = "Good Morning Sir!"
    elif hour >= 12 and hour < 18:
        greeting = "Good Afternoon Sir!"
    else:
        greeting = "Good Evening Sir!"
    
    speak(greeting)
    speak("Jarvis system initialization complete. How can I assist you today?")

# Start the initial greeting sequence
wish_me()

# The Main Infinite Listening Loop
while True:
    # Taking query input from user and parsing for case insensitivity
    query = input("\nEnter Command (Jarvis): ").lower().strip()

    # 1. OFFLINE LOGIC - Graceful terminal exit
    if "offline" in query or "exit" in query or "shutdown" in query:
        speak("Going offline. Goodbye Sir, switching system state to idle.")
        sys.exit()

    # 2. PLAY LOGIC - Targeted YouTube media streaming
    elif query.startswith("play "):
        search_query = query.replace("play ", "").strip()
        speak(f"Playing {search_query} on YouTube, Sir.")
        webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}")

    # 3. SEARCH LOGIC - Dynamic real-time Google search executions
    elif query.startswith("search "):
        search_query = query.replace("search ", "").strip()
        speak(f"Searching Google for {search_query}, Sir.")
        webbrowser.open(f"https://www.google.com/search?q={search_query}")

    # 4. OPEN LOGIC - Dynamic web routing and local application spawning
    elif query.startswith("open "):
        target = query.replace("open ", "").strip()
        
        # If user inputs a direct domain name (e.g., facebook.com, github.com)
        if ".com" in target or ".org" in target or ".net" in target:
            speak(f"Opening {target} directly, Sir.")
            if not target.startswith("http"):
                webbrowser.open(f"https://{target}")
            else:
                webbrowser.open(target)

        # Website specific keywords (Prevents Google Search Redirection)
        elif "youtube" in target:
            speak("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")
        elif "google" in target:
            speak("Opening Google.")
            webbrowser.open("https://www.google.com")
        elif "facebook" in target:
            speak("Opening Facebook.")
            webbrowser.open("https://www.facebook.com")
        elif "instagram" in target:
            speak("Opening Instagram.")
            webbrowser.open("https://www.instagram.com")
        elif "github" in target:
            speak("Opening GitHub.")
            webbrowser.open("https://www.github.com")
            
        # Native Windows System Applications Setup
        elif "calculator" in target or "calc" in target:
            speak("Opening Calculator.")
            os.system("calc")
        elif "notepad" in target:
            speak("Opening Notepad.")
            os.system("notepad")
        elif "visual studio" in target:
            speak("Launching Visual Studio.")
            os.system("start devenv")
        else:
            # Fallback if only the name is written without extension (e.g., "open facebook")
            speak(f"Redirecting to direct URL domain for {target}.")
            webbrowser.open(f"https://www.{target}.com")

    # 5. HARDWARE TELEMETRY LOGIC - Low-overhead hardware diagnostics via psutil
    elif "system status" in query or "cpu" in query or "battery" in query:
        cpu_usage = psutil.cpu_percent(interval=1)
        battery = psutil.sensors_battery()
        
        if battery:
            percent = battery.percent
            speak(f"System CPU load is at {cpu_usage} percent, and battery level is at {percent} percent, Sir.")
        else:
            speak(f"System CPU load is at {cpu_usage} percent, Sir. Battery diagnostics are currently unavailable.")

    # 6. FUN LOGIC - Single-line developer jokes injection
    elif "joke" in query or "tell me a joke" in query:
        joke = pyjokes.get_joke()
        speak(joke)

    # 7. CATCH-ALL SAFETY NET - Fallback mechanism for undefined syntax
    else:
        speak("Command unmatched in local configuration pipeline. Querying global search engines.")
        webbrowser.open(f"https://www.google.com/search?q={query}")
