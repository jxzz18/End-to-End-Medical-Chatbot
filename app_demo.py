from flask import Flask, render_template, jsonify, request
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template('chat.html')

@app.route("/get", methods=["GET", "POST"])
def chat():
    msg = request.form["msg"]
    print(f"User input: {msg}")
    
    # Enhanced demo responses with more detailed medical information
    responses = {
        "hi": "Hello! I'm your medical chatbot. I can help answer general health questions. Please note: Always consult with healthcare professionals for medical advice.",
        "hello": "Hello! I'm your medical chatbot. I can help answer general health questions. Please note: Always consult with healthcare professionals for medical advice.",
        "cold": "For cold symptoms, here are some helpful tips:\n• Rest and stay hydrated\n• Use saline nasal drops\n• Gargle with warm salt water\n• Use a humidifier\n• Take over-the-counter pain relievers if needed\n• If symptoms persist over 10 days or worsen, see a doctor",
        "cough": "For cough relief:\n• Stay hydrated with warm liquids\n• Use honey (not for children under 1)\n• Try steam inhalation\n• Use cough drops or lozenges\n• Avoid irritants like smoke\n• If cough persists over 3 weeks or you cough up blood, see a doctor",
        "fever": "For fever management:\n• Rest and stay hydrated\n• Use cool compresses\n• Take fever-reducing medication (acetaminophen/ibuprofen)\n• Monitor temperature regularly\n• Seek medical attention if fever is over 102°F (39°C) or lasts more than 3 days",
        "headache": "For headache relief:\n• Rest in a dark, quiet room\n• Apply cold compress to forehead\n• Stay hydrated\n• Practice relaxation techniques\n• Take over-the-counter pain relievers\n• If headaches are severe, sudden, or persistent, see a doctor",
        "sore throat": "For sore throat relief:\n• Gargle with warm salt water\n• Use throat lozenges\n• Stay hydrated with warm liquids\n• Avoid irritants like smoke\n• Rest your voice\n• If symptoms persist over a week or you have difficulty swallowing, see a doctor",
        "nausea": "For nausea relief:\n• Eat small, bland meals\n• Stay hydrated with small sips of water\n• Avoid strong smells and spicy foods\n• Try ginger tea or ginger candies\n• Rest and avoid sudden movements\n• If vomiting persists or you can't keep fluids down, see a doctor",
        "diarrhea": "For diarrhea management:\n• Stay hydrated with clear fluids\n• Eat bland foods (BRAT diet: bananas, rice, applesauce, toast)\n• Avoid dairy and fatty foods\n• Use oral rehydration solutions\n• Rest and avoid strenuous activity\n• If diarrhea persists over 3 days or you have blood in stool, see a doctor",
        "fatigue": "For fatigue management:\n• Ensure adequate sleep (7-9 hours)\n• Maintain a regular sleep schedule\n• Eat a balanced diet\n• Stay hydrated\n• Get regular exercise\n• Manage stress levels\n• If fatigue is persistent or severe, see a doctor to rule out underlying conditions"
    }
    
    # Check for keywords in the message with improved matching
    msg_lower = msg.lower()
    response = "I understand you're asking about a medical topic. While I can provide general information, please remember that I'm not a replacement for professional medical advice. Always consult with healthcare professionals for proper diagnosis and treatment."
    
    # Enhanced keyword matching with more comprehensive coverage
    if any(word in msg_lower for word in ["cold", "flu", "runny nose", "congestion", "sneezing", "stuffy nose"]):
        response = responses["cold"]
    elif any(word in msg_lower for word in ["cough", "coughing", "hacking", "cough up"]):
        response = responses["cough"]
    elif any(word in msg_lower for word in ["fever", "temperature", "hot", "burning up", "high temp"]):
        response = responses["fever"]
    elif any(word in msg_lower for word in ["headache", "head pain", "migraine", "head ache", "head hurts", "head is hurting"]):
        response = responses["headache"]
    elif any(word in msg_lower for word in ["sore throat", "throat pain", "swallowing", "throat hurts", "throat is sore"]):
        response = responses["sore throat"]
    elif any(word in msg_lower for word in ["nausea", "nauseous", "sick to stomach", "queasy", "feel sick", "vomiting", "throw up"]):
        response = responses["nausea"]
    elif any(word in msg_lower for word in ["diarrhea", "loose stools", "stomach upset", "bowel", "stomach problems"]):
        response = responses["diarrhea"]
    elif any(word in msg_lower for word in ["fatigue", "tired", "exhausted", "weak", "lethargic", "no energy", "always tired", "tired all the time"]):
        response = responses["fatigue"]
    elif any(word in msg_lower for word in ["hi", "hello", "hey"]):
        response = responses["hi"]
    elif any(word in msg_lower for word in ["period", "periods", "menstrual", "cramp", "cramps", "pms", "menstruation"]):
        response = "For menstrual cramps and period discomfort:\n• Apply heat (heating pad or warm bath)\n• Take over-the-counter pain relievers (ibuprofen, naproxen)\n• Practice gentle exercise or yoga\n• Try relaxation techniques\n• Stay hydrated\n• Consider birth control options for severe cramps\n• If cramps are severe or unusual, consult a healthcare provider"
    elif any(word in msg_lower for word in ["pain", "hurt", "hurting", "ache", "aching", "sore"]):
        response = "For general pain management:\n• Rest the affected area\n• Apply ice for acute pain, heat for chronic pain\n• Take over-the-counter pain relievers as directed\n• Practice gentle stretching\n• Stay hydrated\n• If pain is severe, persistent, or worsening, seek medical attention immediately"
    elif any(word in msg_lower for word in ["sleep", "sleeping", "insomnia", "can't sleep", "trouble sleeping"]):
        response = "For better sleep:\n• Maintain a regular sleep schedule\n• Create a comfortable sleep environment\n• Avoid caffeine and screens before bed\n• Practice relaxation techniques\n• Exercise regularly (but not before bed)\n• If sleep problems persist, consult a healthcare provider"
    elif any(word in msg_lower for word in ["stress", "stressed", "anxiety", "anxious", "worried", "nervous"]):
        response = "For stress and anxiety management:\n• Practice deep breathing exercises\n• Try meditation or mindfulness\n• Get regular exercise\n• Maintain a healthy diet\n• Get adequate sleep\n• Consider talking to a counselor or therapist\n• If anxiety is severe or persistent, seek professional help"
    else:
        # Check for general medical terms
        for keyword, reply in responses.items():
            if keyword in msg_lower:
                response = reply
                break
    
    print(f"Response: {response}")
    return response

if __name__ == '__main__':
    print("Starting Medical Chatbot Demo Server...")
    print("Server will be available at: http://localhost:8080")
    print("This is a demo version that doesn't require API keys")
    app.run(host="0.0.0.0", port=8080, debug=True)
