'''print("Welcome to Medibot AI")
print("⚠️ This bot gives guidance only, not medical diagnosis.\n")

problem = input("Aapko kya problem hai? ")

emergency_symptoms = [
    "saans", "breath", "chest pain",
    "bleeding", "behosh", "unconscious"
]
hii
emergency = False
for symptom in emergency_symptoms:
    if symptom in problem.lower():
        emergency = True
        break

if emergency:
    print("\n🚨 EMERGENCY DETECTED!")
    print("Please go to the nearest hospital immediately.")
else:
    print("\n✅ This does not look like an emergency.")
    print("Please take rest and consult a doctor if problem increases.")'''
# Medibot AI - Offline Multilingual Medical Assistant

print("🩺 Welcome to Medibot AI")
print("⚠️ This bot gives guidance only, not medical diagnosis.\n")

# Step 1: Ask reason
reason = input("Please tell your reason / Apna reason batayein: ").lower()

# Step 2: Detect language (simple logic)
hindi_words = ["mujhe", "hai", "dard", "saans", "bukhar", "problem", "takleef"]
language = "english"

for word in hindi_words:
    if word in reason:
        language = "hindi"
        break

# Step 3: Ask problem clearly
if language == "hindi":
    problem = input("Aapko kya problem hai? Detail mein batayein: ").lower()
else:
    problem = input("What problem are you facing? Please describe: ").lower()

# Step 4: Emergency symptoms list
emergency_symptoms = [
    "saans", "breathing", "chest pain", "heart",
    "bleeding", "behosh", "unconscious", "severe pain",
    "fits", "seizure"
]

# Step 5: Detect emergency
emergency = False
for symptom in emergency_symptoms:
    if symptom in problem:
        emergency = True
        break

# Step 6: AI Response
print("\n🧠 Medibot AI Analysis:")

if emergency:
    if language == "hindi":
        print("🚨 EMERGENCY DETECTED!")
        print("Yeh serious problem lag rahi hai.")
        print("Kripya turant nearest hospital ya doctor ke paas jaayein.")
        print("Medibot AI medicine suggest nahi karega.")
    else:
        print("🚨 EMERGENCY DETECTED!")
        print("This seems to be a serious condition.")
        print("Please go to the nearest hospital or consult a doctor immediately.")
        print("Medibot AI will not suggest medicine.")
else:
    if language == "hindi":
        print("✅ Yeh emergency nahi lag rahi hai.")
        print("Aap rest lein aur basic medicine le sakte hain (doctor ki salah se).")
        print("Agar problem badhe, toh doctor se consult karein.")
    else:
        print("✅ This does not seem to be an emergency.")
        print("You may take basic medicine with caution.")
        print("If the problem increases, consult a doctor.")

# Step 7: Disclaimer
print("\n⚠️ Disclaimer: Medibot AI sirf guidance deta hai, doctor ko replace nahi karta.")

