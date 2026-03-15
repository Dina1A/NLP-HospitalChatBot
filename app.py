from flask import Flask, request, jsonify, render_template
import re

app = Flask(__name__)

# (Intent detection)

patterns = {
    "SymptomCheck": re.compile(
        r"(صداع|ألم في الحلق|سعال|دوخة).*(حرارة|درجة حرارة)?"
        r"|"
        r"(حرارة|درجة حرارة)?.*(صداع|ألم في الحلق|سعال|دوخة)"
    ),
    "MedicationAdvice": re.compile(
        r"(الدواء|باراسيتامول|الجرعة|مسكن).*(أخذ|تناول)?"
        r"|"
        r"(أخذ|تناول)?.*(الدواء|باراسيتامول|الجرعة|مسكن)"
    ),
    "FeverConcern": re.compile(
        r"(حرارتي|درجة حرارة).*(خطيرة|ارتفاع|كيف أخفض|خفض الحرارة)?"
        r"|"
        r"(خطيرة|ارتفاع|كيف أخفض|خفض الحرارة)?.*(حرارتي|درجة حرارة)"
    ),
    "DoctorVisit": re.compile(
        r"(متى أزور الطبيب|هل حالتي خطيرة|أحتاج فحص|زيارة الطبيب)"
    ),
    "DiseaseInfo": re.compile(
        r"(أعراض|الإنفلونزا|السكري|الربو|أخبرني عن|أسباب)"
    ),
    "Emergency": re.compile(
        r"(لا أستطيع التنفس|ألم شديد في الصدر|نزيف حاد)"
    )
}

responses = {
    "SymptomCheck": "يبدو أنك تعاني من أعراض. هل ترغب في معرفة العلاج المناسب أو زيارة الطبيب؟",
    "MedicationAdvice": "لست طبيباً، لكن يمكنك أخذ مسكن حسب التعليمات.",
    "FeverConcern": "حرارتك قد تكون مرتفعة. حاول تبريد جسمك واشرب السوائل، وإذا استمرت استشر طبيباً.",
    "DoctorVisit": "ينصح بزيارة الطبيب إذا كانت الأعراض شديدة أو مستمرة.",
    "DiseaseInfo": "يمكنني تزويدك بمعلومات عامة عن المرض الذي تسأل عنه.",
    "Emergency": "هذه حالة طارئة! اتصل فوراً بالطوارئ أو اذهب لأقرب مستشفى.",
    "Unknown": "عذراً، لم أفهم سؤالك. هل يمكنك إعادة صياغته؟"
}

def detect_intent(user_input):
    for intent, pattern in patterns.items():
        if pattern.search(user_input):
            return intent
    return "Unknown"

def get_bot_reply(user_input):
    intent = detect_intent(user_input)
    return responses[intent]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get_reply", methods=["POST"])
def get_reply():
    user_input = request.json.get("message", "")
    print("Received:", user_input) 
    reply = get_bot_reply(user_input)
    print("Reply:", reply)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)