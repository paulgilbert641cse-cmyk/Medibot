from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
from disease_descriptions import disease_info

app = Flask(__name__)
CORS(app)

# Load environment variables from .env
load_dotenv()
API_KEY = os.getenv("API_KEY")

def normalize_disease_name(name):
    # Lowercase, remove spaces, handle common variants
    name = name.lower().replace(' ', '')
    # Map common variants to canonical names
    variants = {
        'headache': 'Migraine',
        'head ache': 'Migraine',
        'stomachache': 'Gastroenteritis',
        'stomach ache': 'Gastroenteritis',
        'cold': 'Common Cold',
        'commoncold': 'Common Cold',
        'fever': 'Dengue Fever', # Example mapping
    }
    # Try direct mapping
    if name in variants:
        return variants[name]
    # Try matching to keys
    for key in disease_info.keys():
        if name == key.lower().replace(' ', ''):
            return key
    return None

@app.route('/api/disease-info', methods=['GET'])
def get_disease_info():
    disease = request.args.get('disease', '')
    normalized = normalize_disease_name(disease)
    if normalized and normalized in disease_info:
        info = disease_info[normalized]
        return jsonify({"disease": normalized, "info": info})
    else:
        return jsonify({"error": "Disease not found"}), 404

@app.route('/api/predict', methods=['POST'])
def predict_disease():
    # Placeholder: expects JSON with 'symptoms' key
    data = request.get_json()
    symptoms = data.get('symptoms', [])
    # TODO: Integrate with ML model for prediction
    # For now, return a dummy response
    return jsonify({"prediction": "DiseaseName", "confidence": 0.95})


def diagnose_from_text(text):
    """Simple keyword-match based scoring over disease_info descriptions and names."""
    from collections import Counter
    import re

    tokens = re.findall(r"\w+", text.lower())
    counts = Counter(tokens)

    scores = []
    for name, info in disease_info.items():
        score = 0
        name_tokens = re.findall(r"\w+", name.lower())
        desc = info.get('description', '') if isinstance(info, dict) else str(info)
        desc_tokens = re.findall(r"\w+", desc.lower())
        # match name tokens
        for t in name_tokens:
            score += counts.get(t, 0) * 3
        # match description tokens
        for t in desc_tokens:
            score += counts.get(t, 0)
        if score > 0:
            scores.append((name, score))

    scores.sort(key=lambda x: x[1], reverse=True)
    # normalize to confidence 0-1
    if not scores:
        return []
    max_score = scores[0][1]
    results = []
    for name, s in scores[:5]:
        results.append({
            'disease': name,
            'score': s,
            'confidence': round(s / max_score, 2),
            'info': disease_info.get(name)
        })
    return results


@app.route('/api/diagnose', methods=['POST'])
def diagnose_endpoint():
    data = request.get_json() or {}
    text = data.get('text', '')
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    results = diagnose_from_text(text)
    if not results:
        return jsonify({'message': 'No matching diseases found', 'results': []})
    return jsonify({'results': results})


# --- Mental Health Screening API ---
ocd_questions = [
    {'question': 'Do you experience unwanted, intrusive thoughts that cause anxiety (e.g., about contamination, harm, or needing things "just right")?', 'weight': 2},
    {'question': 'Do you perform repetitive behaviors or mental rituals (e.g., excessive washing, checking, counting, or arranging)?', 'weight': 3},
    {'question': 'Do these thoughts or behaviors take up more than 1 hour per day or significantly interfere with your daily life?', 'weight': 3},
    {'question': 'Do you feel distressed when you cannot perform these behaviors or when these thoughts occur?', 'weight': 2},
    {'question': 'Have others noticed or commented on your repetitive behaviors or concerns?', 'weight': 1},
]
anxiety_questions = [
    {'question': 'Do you experience excessive worry about multiple areas of your life?', 'weight': 2},
    {'question': 'Do you have panic attacks (sudden intense fear with physical symptoms)?', 'weight': 2},
    {'question': 'Do you avoid situations or places due to fear or anxiety?', 'weight': 2},
]
mood_questions = [
    {'question': 'Have you felt depressed, sad, or hopeless for 2+ weeks?', 'weight': 3},
    {'question': 'Have you experienced periods of unusually elevated mood or energy?', 'weight': 2},
    {'question': 'Have you had thoughts of self-harm or suicide?', 'weight': 5},
]

@app.route('/api/mental-health-screening', methods=['GET', 'POST'])
def mental_health_screening():
    if request.method == 'GET':
        # Return all questions for frontend to display
        return jsonify({
            'ocd_questions': [q['question'] for q in ocd_questions],
            'anxiety_questions': [q['question'] for q in anxiety_questions],
            'mood_questions': [q['question'] for q in mood_questions],
        })
    elif request.method == 'POST':
        data = request.get_json()
        ocd_responses = data.get('ocd_responses', [])
        anxiety_responses = data.get('anxiety_responses', [])
        mood_responses = data.get('mood_responses', [])

        ocd_score = sum(q['weight'] for q, a in zip(ocd_questions, ocd_responses) if a)
        anxiety_score = sum(q['weight'] for q, a in zip(anxiety_questions, anxiety_responses) if a)
        mood_score = sum(q['weight'] for q, a in zip(mood_questions, mood_responses) if a)
        crisis_risk = mood_score >= 5

        def risk_level(score, thresholds):
            if score >= thresholds[1]: return 'High'
            if score >= thresholds[0]: return 'Moderate'
            return 'Low'

        ocd_risk = risk_level(ocd_score, [5, 8])
        anxiety_risk = risk_level(anxiety_score, [3, 5])
        mood_risk = risk_level(mood_score, [3, 5])

        return jsonify({
            'ocd_score': ocd_score,
            'anxiety_score': anxiety_score,
            'mood_score': mood_score,
            'ocd_risk': ocd_risk,
            'anxiety_risk': anxiety_risk,
            'mood_risk': mood_risk,
            'crisis_risk': crisis_risk,
        })

if __name__ == '__main__':
    app.run(debug=True)
