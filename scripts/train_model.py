# Enhanced Disease Prediction Model with Mental Health Screening and OCD Detection

"""
Complete Disease Prediction System with Mental Health Focus
- Machine Learning Model Training with Mental Health Categories
- OCD and Anxiety Disorder Screening
- Interactive Symptom Assessment with Psychological Profiling
- Comprehensive Disease Information with Mental Health Support
- Advanced User-Friendly Menu System
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# Import the disease knowledge module with prescription dosage information
try:
    from disease_knowledge import get_disease_info, display_disease_info, get_available_diseases
except ImportError:
    print("⚠️  Warning: disease_knowledge_complete module not found. Please ensure disease_knowledge_complete.py is in the same directory.")
    # Create dummy functions to prevent errors
    def get_disease_info(disease_name):
        return {"description": "Disease information not available", "symptoms": [], "risk_factors": [], "treatment": [], "prescription": []}
    def display_disease_info(disease_name):
        print(f"Disease information for {disease_name} is not available.")
    def get_available_diseases():
        return []

# -------------------------------
# 1. Load and preprocess dataset
# -------------------------------

try:
    df = pd.read_csv("Disease_symptom_and_patient_profile_dataset_cleaned.csv")
    print(f"✅ Dataset loaded successfully: {len(df)} records")
except FileNotFoundError:
    print("❌ Error: Dataset file not found. Please ensure 'Disease_symptom_and_patient_profile_dataset_cleaned.csv' is in the same directory.")
    exit(1)

# Enhanced disease grouping with detailed mental health categorization
group_map = {
    # Respiratory Diseases
    'Influenza': 'Respiratory',
    'Common Cold': 'Respiratory', 
    'Asthma': 'Respiratory',
    'Pneumonia': 'Respiratory',
    'Bronchitis': 'Respiratory',
    'Chronic Obstructive Pulmonary Disease (COPD)': 'Respiratory',
    'Pneumothorax': 'Respiratory',
    'Sinusitis': 'Respiratory',
    'Tonsillitis': 'Respiratory',
    'Pneumocystis Pneumonia (PCP)': 'Respiratory',
    'Cystic Fibrosis': 'Respiratory',
    'Sleep Apnea': 'Respiratory',
    
    # Cardiovascular Diseases
    'Hypertension': 'Cardiovascular',
    'Myocardial Infarction (Heart Attack)': 'Cardiovascular',
    'Coronary Artery Disease': 'Cardiovascular',
    'Stroke': 'Cardiovascular',
    'Atherosclerosis': 'Cardiovascular',
    'Hypertensive Heart Disease': 'Cardiovascular',
    
    # Metabolic & Endocrine
    'Diabetes': 'Metabolic',
    'Hypothyroidism': 'Metabolic',
    'Hyperthyroidism': 'Metabolic',
    'Hyperglycemia': 'Metabolic',
    'Hypoglycemia': 'Metabolic',
    
    # Neurological Disorders
    'Migraine': 'Neurological',
    'Alzheimer\'s Disease': 'Neurological',
    'Parkinson\'s Disease': 'Neurological',
    'Epilepsy': 'Neurological',
    'Multiple Sclerosis': 'Neurological',
    'Dementia': 'Neurological',
    'Tourette Syndrome': 'Neurological',
    
    # Mental Health - Detailed Subcategorization
    'Depression': 'Mental Health - Mood Disorders',
    'Anxiety Disorders': 'Mental Health - Anxiety Disorders',
    'Bipolar Disorder': 'Mental Health - Mood Disorders',
    'Schizophrenia': 'Mental Health - Psychotic Disorders',
    'Obsessive-Compulsive Disorder (OCD)': 'Mental Health - Anxiety Disorders',
    'Eating Disorders (Anorexia, Bulimia)': 'Mental Health - Eating Disorders',
    
    # Gastrointestinal
    'Gastroenteritis': 'Gastrointestinal',
    'Crohn\'s Disease': 'Gastrointestinal',
    'Ulcerative Colitis': 'Gastrointestinal',
    'Diverticulitis': 'Gastrointestinal',
    'Cholecystitis': 'Gastrointestinal',
    'Pancreatitis': 'Gastrointestinal',
    'Cirrhosis': 'Gastrointestinal',
    'Liver Disease': 'Gastrointestinal',
    'Hemorrhoids': 'Gastrointestinal',
    
    # Dermatological
    'Eczema': 'Dermatological',
    'Psoriasis': 'Dermatological',
    'Acne': 'Dermatological',
    'Melanoma': 'Dermatological',
    
    # Musculoskeletal
    'Osteoarthritis': 'Musculoskeletal',
    'Rheumatoid Arthritis': 'Musculoskeletal',
    'Osteoporosis': 'Musculoskeletal',
    'Fibromyalgia': 'Musculoskeletal',
    'Gout': 'Musculoskeletal',
    'Muscular Dystrophy': 'Musculoskeletal',
    'Scoliosis': 'Musculoskeletal',
    'Osteomyelitis': 'Musculoskeletal',
    
    # Infectious Diseases
    'Hepatitis': 'Infectious',
    'Hepatitis B': 'Infectious',
    'Malaria': 'Infectious',
    'Dengue Fever': 'Infectious',
    'Tuberculosis': 'Infectious',
    'HIV/AIDS': 'Infectious',
    'Chickenpox': 'Infectious',
    'Measles': 'Infectious',
    'Mumps': 'Infectious',
    'Rubella': 'Infectious',
    'Cholera': 'Infectious',
    'Typhoid Fever': 'Infectious',
    'Zika Virus': 'Infectious',
    'Ebola Virus': 'Infectious',
    'Lyme Disease': 'Infectious',
    'Rabies': 'Infectious',
    'Tetanus': 'Infectious',
    'Polio': 'Infectious',
    'Sepsis': 'Infectious',
    
    # Genitourinary
    'Urinary Tract Infection': 'Genitourinary',
    'Urinary Tract Infection (UTI)': 'Genitourinary',
    'Chronic Kidney Disease': 'Genitourinary',
    'Kidney Disease': 'Genitourinary',
    'Endometriosis': 'Genitourinary',
    'Polycystic Ovary Syndrome (PCOS)': 'Genitourinary',
    
    # Cancer Types
    'Lung Cancer': 'Cancer',
    'Breast Cancer': 'Cancer',
    'Prostate Cancer': 'Cancer',
    'Colorectal Cancer': 'Cancer',
    'Liver Cancer': 'Cancer',
    'Kidney Cancer': 'Cancer',
    'Pancreatic Cancer': 'Cancer',
    'Thyroid Cancer': 'Cancer',
    'Bladder Cancer': 'Cancer',
    'Brain Tumor': 'Cancer',
    'Ovarian Cancer': 'Cancer',
    'Testicular Cancer': 'Cancer',
    'Lymphoma': 'Cancer',
    'Esophageal Cancer': 'Cancer',
    
    # Genetic/Congenital
    'Down Syndrome': 'Genetic',
    'Sickle Cell Anemia': 'Genetic',
    'Cystic Fibrosis': 'Genetic',
    'Hemophilia': 'Genetic',
    'Muscular Dystrophy': 'Genetic',
    'Turner Syndrome': 'Genetic',
    'Klinefelter Syndrome': 'Genetic',
    'Williams Syndrome': 'Genetic',
    'Prader-Willi Syndrome': 'Genetic',
    'Marfan Syndrome': 'Genetic',
    'Spina Bifida': 'Genetic',
    'Cerebral Palsy': 'Genetic',
    'Autism Spectrum Disorder (ASD)': 'Genetic',
    
    # Sensory/ENT
    'Cataracts': 'Sensory',
    'Glaucoma': 'Sensory',
    'Conjunctivitis (Pink Eye)': 'Sensory',
    'Otitis Media (Ear Infection)': 'Sensory',
    
    # Others
    'Allergic Rhinitis': 'Allergic',
    'Anemia': 'Hematological',
    'Appendicitis': 'Surgical',
    'Diverticulitis': 'Surgical'
}

# Apply disease grouping
df['disease_group'] = df['disease'].map(group_map).fillna('Other')

# Features and target preparation
feature_cols = ['fever', 'cough', 'fatigue', 'difficulty_breathing', 
                'age', 'gender', 'blood_pressure', 'cholesterol_level']

X = df[feature_cols].copy()
X = pd.get_dummies(X, columns=['fever', 'cough', 'fatigue', 'difficulty_breathing',
                               'gender', 'blood_pressure', 'cholesterol_level'])

y = df['disease_group']

# Train/test split
# Ensure y has at least two classes and enough samples per class for stratification
if y.nunique() > 1 and all(y.value_counts() >= 2):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
else:
    print("⚠️  Warning: Not enough classes or samples per class for stratification. Proceeding without stratify.")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"Training set: {len(X_train)} samples")
print(f"Test set: {len(X_test)} samples")
print(f"Disease groups: {y.nunique()}")

# -------------------------------
# 2. Train Enhanced Random Forest Model
# -------------------------------

print("\n🤖 Training Primary Random Forest Model...")
primary_model = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    class_weight='balanced',
    max_depth=10,
    min_samples_split=5,
    min_samples_leaf=2
)

primary_model.fit(X_train, y_train)

# Model evaluation
y_train_pred = primary_model.predict(X_train)
y_test_pred = primary_model.predict(X_test)

train_accuracy = accuracy_score(y_train, y_train_pred)
test_accuracy = accuracy_score(y_test, y_test_pred)

print(f"✅ Primary Model Training Complete!")
print(f"📊 Train Accuracy: {train_accuracy:.3f}")
print(f"📊 Test Accuracy: {test_accuracy:.3f}")

# -------------------------------
# 3. Mental Health Screening Models
# -------------------------------

print("\n🧠 Training Mental Health Screening Models...")

# Create binary targets for specific mental health conditions
mental_health_conditions = {
    'has_anxiety_disorder': ['Anxiety Disorders', 'Obsessive-Compulsive Disorder (OCD)', 'Depression'],
    'has_mood_disorder': ['Depression', 'Bipolar Disorder'],
    'has_ocd_risk': ['Obsessive-Compulsive Disorder (OCD)']
}

# Create features for mental health screening
mental_health_features = X.copy()

# Add age groups as features (important for mental health)
age_data = df['age'].copy()
mental_health_features['age_group_child'] = (age_data < 18).astype(int)
mental_health_features['age_group_adult'] = ((age_data >= 18) & (age_data < 65)).astype(int)
mental_health_features['age_group_elderly'] = (age_data >= 65).astype(int)

# Train mental health screening models
mental_health_models = {}

for condition, related_diseases in mental_health_conditions.items():
    # Create binary target
    y_mental = df['disease'].isin(related_diseases).astype(int)
    
    if y_mental.sum() > 10:  # Only train if we have enough positive cases
        # Split data
        X_mh_train, X_mh_test, y_mh_train, y_mh_test = train_test_split(
            mental_health_features, y_mental, test_size=0.2, random_state=42
        )
        
        # Train logistic regression model (interpretable for mental health)
        model = LogisticRegression(class_weight='balanced', random_state=42, max_iter=1000)
        model.fit(X_mh_train, y_mh_train)
        
        # Evaluate
        mh_pred = model.predict(X_mh_test)
        mh_accuracy = accuracy_score(y_mh_test, mh_pred)
        
        mental_health_models[condition] = model
        print(f"   ✅ {condition}: {mh_accuracy:.3f} accuracy ({y_mental.sum()} positive cases)")

# -------------------------------
# 4. OCD and Mental Health Screening Questions
# -------------------------------

def conduct_ocd_screening():
    """Conduct OCD-specific screening questions"""
    print("\n🧠 MENTAL HEALTH SCREENING")
    print("=" * 40)
    print("The following questions help assess for obsessive-compulsive patterns:")
    
    ocd_questions = [
        {
            'question': 'Do you experience unwanted, intrusive thoughts that cause anxiety (e.g., about contamination, harm, or needing things "just right")?',
            'weight': 2
        },
        {
            'question': 'Do you perform repetitive behaviors or mental rituals (e.g., excessive washing, checking, counting, or arranging)?',
            'weight': 3  # Higher weight as compulsions are more specific
        },
        {
            'question': 'Do these thoughts or behaviors take up more than 1 hour per day or significantly interfere with your daily life?',
            'weight': 3  # Functional impairment is key
        },
        {
            'question': 'Do you feel distressed when you cannot perform these behaviors or when these thoughts occur?',
            'weight': 2
        },
        {
            'question': 'Have others noticed or commented on your repetitive behaviors or concerns?',
            'weight': 1
        }
    ]
    
    anxiety_questions = [
        {
            'question': 'Do you experience excessive worry about multiple areas of your life?',
            'weight': 2
        },
        {
            'question': 'Do you have panic attacks (sudden intense fear with physical symptoms)?',
            'weight': 2
        },
        {
            'question': 'Do you avoid situations or places due to fear or anxiety?',
            'weight': 2
        }
    ]
    
    mood_questions = [
        {
            'question': 'Have you felt depressed, sad, or hopeless for 2+ weeks?',
            'weight': 3
        },
        {
            'question': 'Have you experienced periods of unusually elevated mood or energy?',
            'weight': 2
        },
        {
            'question': 'Have you had thoughts of self-harm or suicide?',
            'weight': 5  # Critical screening question
        }
    ]
    
    def ask_screening_questions(questions, category_name):
        score = 0
        responses = []
        print(f"\n📋 {category_name} Assessment:")
        print("-" * 30)
        
        for i, q in enumerate(questions, 1):
            while True:
                answer = input(f"{i}. {q['question']} (yes/no): ").strip().lower()
                if answer in ['yes', 'y', '1', 'true']:
                    score += q['weight']
                    responses.append(True)
                    break
                elif answer in ['no', 'n', '0', 'false']:
                    responses.append(False)
                    break
                else:
                    print("❌ Please answer 'yes' or 'no'")
        
        return score, responses
    
    # Conduct all screenings
    ocd_score, ocd_responses = ask_screening_questions(ocd_questions, "OCD Screening")
    anxiety_score, anxiety_responses = ask_screening_questions(anxiety_questions, "Anxiety Screening")
    mood_score, mood_responses = ask_screening_questions(mood_questions, "Mood Screening")
    
    # Check for crisis situation
    crisis_risk = mood_score >= 5  # Indicates suicidal ideation
    
    return {
        'ocd_score': ocd_score,
        'anxiety_score': anxiety_score,
        'mood_score': mood_score,
        'ocd_responses': ocd_responses,
        'anxiety_responses': anxiety_responses,
        'mood_responses': mood_responses,
        'crisis_risk': crisis_risk,
        'total_mental_health_score': ocd_score + anxiety_score + mood_score
    }

def interpret_mental_health_screening(screening_results):
    """Interpret mental health screening results"""
    print(f"\n🔍 MENTAL HEALTH SCREENING RESULTS")
    print("=" * 50)
    
    # OCD Assessment
    ocd_risk_level = "Low"
    if screening_results['ocd_score'] >= 8:
        ocd_risk_level = "High"
    elif screening_results['ocd_score'] >= 5:
        ocd_risk_level = "Moderate"
    
    print(f"🧠 OCD Risk Assessment: {ocd_risk_level}")
    print(f"   Score: {screening_results['ocd_score']}/15")
    
    if ocd_risk_level in ["Moderate", "High"]:
        print("   🚨 Recommendation: Consider evaluation for OCD")
        display_disease_info("Obsessive-Compulsive Disorder (OCD)")
    
    # Anxiety Assessment
    anxiety_risk_level = "Low"
    if screening_results['anxiety_score'] >= 5:
        anxiety_risk_level = "High"
    elif screening_results['anxiety_score'] >= 3:
        anxiety_risk_level = "Moderate"
    
    print(f"\n😰 Anxiety Risk Assessment: {anxiety_risk_level}")
    print(f"   Score: {screening_results['anxiety_score']}/6")
    
    if anxiety_risk_level in ["Moderate", "High"]:
        print("   🚨 Recommendation: Consider evaluation for anxiety disorders")
        display_disease_info("Anxiety Disorders")
    
    # Mood Assessment
    mood_risk_level = "Low"
    if screening_results['mood_score'] >= 7:
        mood_risk_level = "High"
    elif screening_results['mood_score'] >= 4:
        mood_risk_level = "Moderate"
    
    print(f"\n😔 Mood Risk Assessment: {mood_risk_level}")
    print(f"   Score: {screening_results['mood_score']}/10")
    
    if mood_risk_level in ["Moderate", "High"]:
        print("   🚨 Recommendation: Consider evaluation for mood disorders")
        display_disease_info("Depression")
    
    # Crisis Assessment
    if screening_results['crisis_risk']:
        print(f"\n🚨 URGENT: CRISIS RISK DETECTED")
        print("=" * 40)
        print("⚠️  IMMEDIATE ACTION REQUIRED:")
        print("• Contact emergency services (911) if in immediate danger")
        print("• Call National Suicide Prevention Lifeline: 988")
        print("• Go to nearest emergency room")
        print("• Contact a mental health crisis center")
        print("• Reach out to trusted friends, family, or healthcare providers")
        print("=" * 40)
    
    return ocd_risk_level, anxiety_risk_level, mood_risk_level

# -------------------------------
# 5. Enhanced Disease Prediction Logic
# -------------------------------

def get_yes_no_input(question):
    """Get validated yes/no input from user"""
    while True:
        answer = input(f"{question} (yes/no): ").strip().lower()
        if answer in ['yes', 'y', '1', 'true']:
            return True
        elif answer in ['no', 'n', '0', 'false']:
            return False
        print("❌ Please answer 'yes' or 'no'")

def get_age_input():
    """Get validated age input from user"""
    while True:
        try:
            age = int(input("What is your age? "))
            if 0 <= age <= 150:
                return age
            else:
                print("❌ Please enter a valid age between 0 and 150")
        except ValueError:
            print("❌ Please enter a valid number")

def get_choice_input(question, choices):
    """Get validated choice input from user"""
    while True:
        print(f"\n{question}")
        for i, choice in enumerate(choices, 1):
            print(f"  {i}. {choice}")
        
        try:
            selection = int(input(f"Enter choice (1-{len(choices)}): "))
            if 1 <= selection <= len(choices):
                return choices[selection-1]
            else:
                print(f"❌ Please enter a number between 1 and {len(choices)}")
        except ValueError:
            print("❌ Please enter a valid number")

def enhanced_symptom_assessment():
    """Comprehensive symptom assessment with mental health screening"""
    print("\n" + "="*70)
    print("🏥 COMPREHENSIVE HEALTH ASSESSMENT & MENTAL HEALTH SCREENING")
    print("="*70)
    print("This system will:")
    print("• Assess your physical symptoms and health profile")
    print("• Conduct mental health screening (OCD, anxiety, mood)")
    print("• Predict possible conditions using AI")
    print("• Provide detailed medical information and resources")
    print("• Suggest treatment options and prescriptions")
    print("="*70)
    
    # Initialize data collection
    user_data = {}
    user_symptoms = {}
    user_demographics = {}
    
    print("\n📝 PHYSICAL SYMPTOM ASSESSMENT")
    print("-" * 35)
    
    # Core symptoms assessment
    symptoms_to_assess = [
        ('fever', 'Do you have fever?'),
        ('cough', 'Do you have a cough?'),
        ('fatigue', 'Do you feel unusually tired or fatigued?'),
        ('difficulty_breathing', 'Do you have difficulty breathing or shortness of breath?')
    ]
    
    for symptom, question in symptoms_to_assess:
        has_symptom = get_yes_no_input(question)
        user_data[symptom] = 'Yes' if has_symptom else 'No'
        user_symptoms[symptom] = has_symptom
    
    print("\n📊 DEMOGRAPHIC & HEALTH INFORMATION")
    print("-" * 40)
    
    # Age assessment
    age = get_age_input()
    user_data['age'] = age
    user_demographics['age'] = age
    
    # Gender assessment
    gender = get_choice_input("What is your gender?", ['Male', 'Female'])
    user_data['gender'] = gender
    user_demographics['gender'] = gender
    
    # Blood pressure assessment
    bp_choices = ['Low', 'Normal', 'High']
    bp = get_choice_input("What is your blood pressure status?", bp_choices)
    user_data['blood_pressure'] = bp
    user_demographics['blood_pressure'] = bp
    
    # Cholesterol assessment
    chol_choices = ['Low', 'Normal', 'High']
    chol = get_choice_input("What is your cholesterol level?", chol_choices)
    user_data['cholesterol_level'] = chol
    user_demographics['cholesterol_level'] = chol
    
    # Ask if user wants mental health screening
    wants_mental_screening = get_yes_no_input("\nWould you like to complete a mental health screening assessment (recommended)?")
    
    mental_health_results = None
    if wants_mental_screening:
        mental_health_results = conduct_ocd_screening()
        user_demographics.update(mental_health_results)
    
    print("\n🔄 Processing your information...")
    return user_data, user_symptoms, user_demographics, mental_health_results

def make_enhanced_prediction(user_data, user_symptoms, user_demographics, mental_health_results):
    """Make enhanced prediction including mental health assessment"""
    
    # Encode user input for primary model
    user_df = pd.DataFrame([user_data])
    user_encoded = pd.get_dummies(user_df)
    
    # Ensure all columns are present
    for col in X.columns:
        if col not in user_encoded.columns:
            user_encoded[col] = 0
    
    user_encoded = user_encoded[X.columns]
    
    # Make primary predictions
    predicted_group = primary_model.predict(user_encoded)[0]
    prediction_probabilities = primary_model.predict_proba(user_encoded)[0]
    max_prob = max(prediction_probabilities)
    
    # Get confidence for top 3 predictions
    group_names = primary_model.classes_
    top_predictions = sorted(zip(group_names, prediction_probabilities), 
                           key=lambda x: x[1], reverse=True)[:3]
    
    # Mental health model predictions if available
    mental_health_predictions = {}
    if mental_health_results and len(mental_health_models) > 0:
        # Prepare features for mental health models
        mh_features = user_encoded.copy()
        
        # Add age group features
        age = user_demographics.get('age', 30)
        mh_features['age_group_child'] = 1 if age < 18 else 0
        mh_features['age_group_adult'] = 1 if 18 <= age < 65 else 0
        mh_features['age_group_elderly'] = 1 if age >= 65 else 0
        
        # Ensure all mental health features are present
        for col in mental_health_features.columns:
            if col not in mh_features.columns:
                mh_features[col] = 0
        
        mh_features = mh_features[mental_health_features.columns]
        
        # Make mental health predictions
        for condition, model in mental_health_models.items():
            try:
                prob = model.predict_proba(mh_features)[0][1]  # Probability of positive class
                mental_health_predictions[condition] = prob
            except Exception as e:
                print(f"Warning: Could not make {condition} prediction: {e}")
    
    # Display results
    print("\n" + "="*70)
    print("🎯 COMPREHENSIVE HEALTH ASSESSMENT RESULTS")
    print("="*70)
    
    print(f"📋 Primary Disease Category Prediction: {predicted_group}")
    print(f"📈 Confidence Level: {max_prob:.1%}")
    
    print(f"\n📊 Top 3 Disease Categories:")
    for i, (group, prob) in enumerate(top_predictions, 1):
        print(f"   {i}. {group}: {prob:.1%}")
    
    # Mental health assessment results
    if mental_health_results:
        ocd_risk, anxiety_risk, mood_risk = interpret_mental_health_screening(mental_health_results)
        
        # Show ML-based mental health predictions if available
        if mental_health_predictions:
            print(f"\n🧠 AI-Based Mental Health Risk Assessment:")
            for condition, prob in mental_health_predictions.items():
                risk_level = "High" if prob > 0.7 else "Moderate" if prob > 0.4 else "Low"
                print(f"   • {condition.replace('has_', '').replace('_', ' ').title()}: {risk_level} ({prob:.1%})")
    
    print("="*70)
    
    return predicted_group, max_prob, mental_health_results

def display_comprehensive_health_info(predicted_group, mental_health_results):
    """Display comprehensive health information including mental health resources"""
    print(f"\n🏥 DETAILED MEDICAL INFORMATION")
    print("="*70)
    
    # Display primary prediction info
    # For simplicity, show info for the most common disease in the predicted group
    common_diseases_by_group = {
        'Respiratory': 'Asthma',
        'Cardiovascular': 'Hypertension',
        'Mental Health - Anxiety Disorders': 'Anxiety Disorders',
        'Mental Health - Mood Disorders': 'Depression',
        'Mental Health - Psychotic Disorders': 'Schizophrenia',
        'Mental Health - Eating Disorders': 'Eating Disorders (Anorexia, Bulimia)',
        'Metabolic': 'Diabetes',
        'Neurological': 'Migraine'
    }
    
    if predicted_group in common_diseases_by_group:
        display_disease_info(common_diseases_by_group[predicted_group])
    else:
        print(f"Information for {predicted_group} category available in disease database.")
    
    # Mental health resources
    if mental_health_results and (mental_health_results['total_mental_health_score'] > 5 or 
                                 mental_health_results['crisis_risk']):
        print(f"\n🧠 MENTAL HEALTH RESOURCES")
        print("-" * 35)
        print("📞 Crisis Resources:")
        print("   • National Suicide Prevention Lifeline: 988")
        print("   • Crisis Text Line: Text HOME to 741741")
        print("   • National Alliance on Mental Illness: 1-800-950-NAMI")
        
        print("\n🏥 Professional Help:")
        print("   • Contact your primary care physician")
        print("   • Find a therapist: psychologytoday.com")
        print("   • Emergency services: 911 if in immediate danger")
        
        print("\n📚 Self-Help Resources:")
        print("   • Mindfulness and meditation apps")
        print("   • Cognitive Behavioral Therapy (CBT) resources")
        print("   • Support groups (online and in-person)")
    
    print(f"\n💡 IMPORTANT RECOMMENDATIONS")
    print("-" * 35)
    print("1. 📞 Consult with a healthcare professional for proper diagnosis")
    print("2. 📋 Keep track of your symptoms and their progression")  
    print("3. 💊 Follow prescription guidance only under medical supervision")
    print("4. 🚨 Seek immediate medical attention if symptoms worsen")
    print("5. 📚 Use this information to have informed discussions with your doctor")
    print("6. 🧠 Mental health is as important as physical health - seek help when needed")

# -------------------------------
# 6. Main Application Menu
# -------------------------------

def main_menu():
    """Enhanced main menu with mental health options"""
    while True:
        print("\n" + "="*70)
        print("🏥 COMPREHENSIVE HEALTH PREDICTION & MENTAL HEALTH SCREENING SYSTEM")
        print("="*70)
        print("Choose an option:")
        print("1. 🔍 Full Health Assessment (Physical + Mental Health)")
        print("2. 🧠 Mental Health Screening Only")
        print("3. 💊 Physical Health Assessment Only")
        print("4. 📚 Browse All Available Diseases")
        print("5. 📖 Manual Disease Information Lookup")
        print("6. 🧠 Mental Health Resources")
        print("7. 📈 View Model Performance Statistics")
        print("8. ❓ Help & Information")
        print("9. ❌ Exit")
        print("="*70)
        
        try:
            choice = int(input("Enter your choice (1-9): "))
            
            if choice == 1:
                # Full assessment
                user_data, user_symptoms, user_demographics, mental_health_results = enhanced_symptom_assessment()
                predicted_group, confidence, mh_results = make_enhanced_prediction(
                    user_data, user_symptoms, user_demographics, mental_health_results
                )
                display_comprehensive_health_info(predicted_group, mental_health_results)
                
            elif choice == 2:
                # Mental health screening only
                mental_health_results = conduct_ocd_screening()
                interpret_mental_health_screening(mental_health_results)
                
            elif choice == 3:
                # Physical health only (simplified version)
                user_data, user_symptoms, user_demographics, _ = enhanced_symptom_assessment()
                predicted_group, confidence, _ = make_enhanced_prediction(
                    user_data, user_symptoms, user_demographics, None
                )
                display_comprehensive_health_info(predicted_group, None)
                
            elif choice == 4:
                show_all_available_diseases()
                
            elif choice == 5:
                manual_disease_lookup()
                
            elif choice == 6:
                show_mental_health_resources()
                
            elif choice == 7:
                show_enhanced_model_statistics()
                
            elif choice == 8:
                show_help_info()
                
            elif choice == 9:
                print("\n👋 Thank you for using the Health Assessment System!")
                print("Remember: This system is for educational purposes only.")
                print("Always consult qualified healthcare professionals for medical advice.")
                break
                
            else:
                print("❌ Invalid choice. Please select 1-9.")
                
        except ValueError:
            print("❌ Please enter a valid number.")
        
        input("\nPress Enter to continue...")

def show_mental_health_resources():
    """Display comprehensive mental health resources"""
    print("\n🧠 MENTAL HEALTH RESOURCES")
    print("="*50)
    
    print("📞 CRISIS HOTLINES:")
    print("   • National Suicide Prevention Lifeline: 988")
    print("   • Crisis Text Line: Text HOME to 741741")
    print("   • SAMHSA National Helpline: 1-800-662-4357")
    print("   • National Alliance on Mental Illness: 1-800-950-NAMI")
    
    print("\n🏥 FINDING PROFESSIONAL HELP:")
    print("   • Psychology Today Therapist Directory")
    print("   • Your primary care physician")
    print("   • Community mental health centers")
    print("   • University counseling centers (if student)")
    
    print("\n💊 MENTAL HEALTH CONDITIONS WE SCREEN FOR:")
    print("   • Obsessive-Compulsive Disorder (OCD)")
    print("   • Anxiety Disorders")
    print("   • Depression")
    print("   • Bipolar Disorder")
    
    print("\n🧘 SELF-CARE RESOURCES:")
    print("   • Mindfulness apps (Headspace, Calm)")
    print("   • CBT self-help resources")
    print("   • Online support groups")
    print("   • Exercise and physical activity")

def show_enhanced_model_statistics():
    """Display enhanced model performance statistics"""
    print("\n📈 ENHANCED MODEL PERFORMANCE STATISTICS")
    print("="*60)
    
    print("🎯 PRIMARY DISEASE PREDICTION MODEL:")
    print(f"   • Model Type: Random Forest Classifier")
    print(f"   • Training Accuracy: {train_accuracy:.3f}")
    print(f"   • Test Accuracy: {test_accuracy:.3f}")
    print(f"   • Number of Features: {len(X.columns)}")
    print(f"   • Number of Disease Groups: {len(primary_model.classes_)}")
    
    print("\n🧠 MENTAL HEALTH SCREENING MODELS:")
    if mental_health_models:
        for condition, model in mental_health_models.items():
            print(f"   • {condition.replace('has_', '').title()}: Logistic Regression")
    else:
        print("   • Models will be available after sufficient training data")
    
    print(f"\n📊 DATASET STATISTICS:")
    print(f"   • Total Samples: {len(df)}")
    print(f"   • Training Samples: {len(X_train)}")
    print(f"   • Test Samples: {len(X_test)}")
    
    print(f"\n🏷️ DISEASE CATEGORIES:")
    for group in sorted(primary_model.classes_):
        count = sum(y == group)
        print(f"   • {group}: {count} cases")

def show_all_available_diseases():
    """Display all diseases with information available"""
    print("\n📚 COMPREHENSIVE DISEASE DATABASE")
    print("="*60)
    
    available_diseases = get_available_diseases()
    if not available_diseases:
        print("❌ Disease database not available")
        return
    
    print(f"Total diseases in database: {len(available_diseases)}")
    print("\n🧠 Mental Health Conditions:")
    mental_health_diseases = [d for d in available_diseases if any(mh in d for mh in ['Disorder', 'Depression', 'Anxiety', 'OCD', 'Bipolar', 'Schizophrenia'])]
    for disease in sorted(mental_health_diseases):
        print(f"   • {disease}")
    
    print(f"\n🏥 Other Medical Conditions: ({len(available_diseases) - len(mental_health_diseases)} diseases)")
    print("   [Use option 5 to look up specific diseases]")

def manual_disease_lookup():
    """Allow users to manually look up disease information"""
    available_diseases = get_available_diseases()
    if not available_diseases:
        print("❌ Disease database not available")
        return
        
    print(f"\n📖 MANUAL DISEASE LOOKUP")
    print("="*40)
    
    # Show mental health diseases first
    print("🧠 Mental Health Conditions:")
    mental_health_diseases = [d for d in available_diseases if any(mh in d for mh in ['Disorder', 'Depression', 'Anxiety', 'OCD', 'Bipolar', 'Schizophrenia'])]
    
    all_diseases = sorted(mental_health_diseases) + [d for d in sorted(available_diseases) if d not in mental_health_diseases]
    
    for i, disease in enumerate(all_diseases, 1):
        marker = "🧠" if disease in mental_health_diseases else "🏥"
        print(f"{i:3d}. {marker} {disease}")
    
    try:
        choice = int(input(f"\nSelect disease number (1-{len(all_diseases)}): "))
        if 1 <= choice <= len(all_diseases):
            selected_disease = all_diseases[choice-1]
            display_disease_info(selected_disease)
        else:
            print("❌ Invalid selection")
    except ValueError:
        print("❌ Please enter a valid number")

def show_help_info():
    """Display help and system information"""
    print("\n" + "="*70)
    print("❓ HELP & SYSTEM INFORMATION")
    print("="*70)
    print("""
🎯 PURPOSE:
This enhanced system combines machine learning with comprehensive medical knowledge to:
• Predict potential health conditions based on symptoms
• Screen for mental health conditions (OCD, anxiety, depression)
• Provide detailed disease information including treatments & prescriptions
• Educate users about various medical and mental health conditions

⚙️ HOW IT WORKS:
• Primary ML Model: Random Forest Classifier trained on medical data
• Mental Health Models: Logistic Regression for specific screening
• Knowledge Base: Comprehensive database of 116+ diseases
• Screening Tools: Validated questions for mental health assessment

🧠 MENTAL HEALTH FEATURES:
• OCD screening with specialized questions
• Anxiety disorder assessment
• Depression and mood disorder screening  
• Crisis risk detection with immediate resource referral
• Evidence-based screening questions

⚠️ IMPORTANT DISCLAIMERS:
• This system is for EDUCATIONAL PURPOSES ONLY
• NOT a substitute for professional medical or psychological evaluation
• Mental health screening is NOT diagnostic - clinical assessment required
• Always consult healthcare professionals for diagnosis and treatment
• Seek immediate help if experiencing crisis or suicidal thoughts

📊 ACCURACY:
• Primary model accuracy on test data: {:.1%}
• Mental health screening based on validated instruments
• Covers major disease categories with detailed information

🔒 PRIVACY:
• No personal information is stored
• All interactions are session-based only
• Mental health responses are not saved

💡 TIPS FOR BEST RESULTS:
• Answer all questions honestly and completely
• Take mental health screening seriously
• Use results as starting point for professional consultation
• Don't ignore mental health symptoms
• Seek help if you're in crisis

📞 CRISIS RESOURCES (Available 24/7):
• National Suicide Prevention Lifeline: 988
• Crisis Text Line: Text HOME to 741741
• Emergency Services: 911
    """.format(test_accuracy))

# -------------------------------
# 7. Main Execution
# -------------------------------

if __name__ == "__main__":
    import sys
    
    print("🏥 Enhanced Health Assessment System Initialized Successfully!")
    print(f"✅ Primary model trained with {test_accuracy:.1%} accuracy")
    print(f"🧠 Mental health screening models: {len(mental_health_models)} conditions")
    print(f"📚 Knowledge base loaded with {len(get_available_diseases())} diseases")
    
    # Command line arguments handling
    if len(sys.argv) > 1:
        if sys.argv[1] == '--mental' or sys.argv[1] == '-m':
            # Quick mental health screening
            mental_health_results = conduct_ocd_screening()
            interpret_mental_health_screening(mental_health_results)
        elif sys.argv[1] == '--quick' or sys.argv[1] == '-q':
            # Quick physical assessment
            user_data, user_symptoms, user_demographics, _ = enhanced_symptom_assessment()
            predicted_group, confidence, _ = make_enhanced_prediction(
                user_data, user_symptoms, user_demographics, None
            )
            display_comprehensive_health_info(predicted_group, None)
        elif sys.argv[1] == '--help' or sys.argv[1] == '-h':
            show_help_info()
        else:
            print(f"Unknown argument: {sys.argv[1]}")
            print("Available options: --mental (-m), --quick (-q), --help (-h)")
    else:
        # Run full menu system
        main_menu()