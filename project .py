from voice_module import speak, listen
speak("welcome to Medibot  AI")
speak("This bot provides guidance of your medical problem that are you facing and it doesn't tell about medicines ")

# step 1: ask question
reason = listen("Are you facing same problem / apkoo kuchh huaa he kya : ").lower() 

# step 2:Simple language detection 
hindi_words = ["muje","dhard","hai","bhkar","saas","problem","sar","pet","bodypain","takleef","horhi"]
language = "english"

for word in hindi_words:
    if word in reason:
        language = "hindi"
        break
# step 3 : ask problem 
if language == "hindi":
    speak("What problem are you facing?")
    problem = listen()
else:
    problem = ("what the problem are you facing: ")

# step 4 : emergengy symptoms list 
emergency_symptons = [
   "saas","breathing","chest pain","heart","bleeding","behosh","unconscious","severe pain"] 

# step 5:  Emergency detection
emergency = False
for symptom in emergency_symptons:
    if symptom in problem:
        emergency = True
        break

# Step 6: Medicine & precaution database (safe & basic)
medicine_db = {
    "bukhar": ("Paracetamol", "Rest lein, paani zyada piyen"),
    "fever": ("Paracetamol", "Drink plenty of fluids and take rest"),
    "headache": ("Paracetamol", "Avoid screen time and rest"),
    "sar dard": ("Paracetamol", "Zyada screen use na karein"),
    "cold": ("Antihistamine", "Stay warm and avoid cold drinks"),
    "cough": ("Cough syrup", "Warm water and steam inhalation"),
    "pet dard": ("Antacid", "Light food khayein"),
    "stomach pain": ("Antacid", "Avoid spicy food")
}

# step 7 : ai response 
speak("\n medibot ai analysis:")

if emergency:
    if emergency == "hindi":
        speak("🚨emergency detection")
        speak("Yeh serious medical emergency lag rahi hai.")
        speak("Kripya turant nearest hospital ya doctor se sampark karein.")
        speak("Medibot AI medicine suggest nahi karega.")
    else:
        speak("Emergency detected")
        speak("This appears to be a serious medical emergency.")
        speak("Please visit the nearest hospital or consult a doctor immediately.")
        speak("Medibot AI will not suggest medicine.")
else:
    found = False
    for key in medicine_db:
        if key in problem:
            med, precaution = medicine_db[key]
            found = True
            if language == "hindi":
                speak("✅ Emergency nahi hai.")
                speak(f"💊 Suggested Medicine: {med}")
                speak(f"🛡️ Precaution: {precaution}")
            else:
                speak("✅ This does not seem to be an emergency.")
                speak(f"💊 Suggested Medicine: {med}")
                speak(f"🛡️ Precaution: {precaution}")
            break

    if not found:
        if language == "hindi":
            speak("ℹ️ Problem clearly identify nahi ho paayi.")
            speak("Kripya doctor se consult karein.")
        else:
            speak("ℹ️ Unable to clearly identify the problem.")
            speak("Please consult a doctor.")
# Step 8: Disclaimer
print("\n⚠️ Disclaimer: Medibot AI sirf guidance deta hai, diagnosis ya treatment nahi karta.")
