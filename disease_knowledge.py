"""
Comprehensive Disease Knowledge Module with Prescription Dosage Information

This module contains detailed medical information about 116+ diseases including:
- Detailed descriptions
- Common symptoms  
- Risk factors
- Treatment options
- Prescription medications with accurate dosages

This module is designed to work with the disease prediction model.
"""

# -----------------------------------------
# Medication Dosage Information
# -----------------------------------------

MEDICATION_DOSAGE = {
    'Paracetamol': '500 mg every 4-6 hours (max 4 g/day)',
    'Acetaminophen': '500 mg every 4-6 hours (max 4 g/day)',
    'Ibuprofen': '200-400 mg every 4-6 hours (max 1.2 g/day non-prescription)',
    'Aspirin': '81-325 mg orally daily (cardiovascular prophylaxis)',
    'Metformin': '500 mg orally twice daily with meals (max 2 g/day)',
    'Insulin': 'Dosage individualized based on blood glucose levels',
    'Lisinopril': '10 mg orally once daily (range 2.5-40 mg/day)',
    'Amlodipine': '5 mg orally once daily (max 10 mg/day)',
    'Hydrochlorothiazide': '25 mg orally once daily (range 12.5-50 mg/day)',
    'Losartan': '50 mg orally once daily (range 25-100 mg/day)',
    'Metoprolol': '25-50 mg twice daily (range 100-450 mg/day)',
    'Oseltamivir (Tamiflu)': '75 mg orally twice daily for 5 days',
    'Albuterol inhaler': '2 puffs (180 mcg) every 4-6 hours as needed',
    'Fluticasone': '1-2 inhalations (100-500 mcg) twice daily',
    'Prednisone': '5-60 mg orally daily depending on condition',
    'Amoxicillin': '500 mg orally every 8 hours',
    'Azithromycin': '500 mg on day 1, then 250 mg daily on days 2-5',
    'Doxycycline': '100 mg orally twice daily',
    'Ciprofloxacin': '500 mg orally every 12 hours',
    'Trimethoprim-sulfamethoxazole': '800/160 mg orally every 12 hours',
    'Nitrofurantoin': '100 mg orally twice daily for 5 days',
    'Levothyroxine': '1.6 mcg/kg orally daily; adjust based on TSH',
    'Methotrexate': '7.5-25 mg orally or IM once weekly',
    'Hydroxychloroquine': '200-400 mg orally daily',
    'Sumatriptan': '50-100 mg orally at onset; may repeat after 2 hours (max 200 mg/day)',
    'Topiramate': '50 mg orally twice daily (titrate up)',
    'Warfarin': 'Dosage individualized to INR (start 5 mg daily)',
    'Clopidogrel': '75 mg orally daily',
    'Atorvastatin': '10-80 mg orally once daily',
    'Interferon beta': '44 mcg SC three times/week (product-specific)',
    'Donepezil': '5-10 mg orally once daily',
    'Sertraline': '50 mg orally daily (range 25-200 mg/day)',
    'Fluoxetine': '20 mg orally daily (range 10-80 mg/day)',
    'Morphine': '10-30 mg every 4 hours (severe pain)',
    'Furosemide': '20-80 mg orally daily',
    'Digoxin': '0.125-0.25 mg orally daily',
    'Phenytoin': '300 mg orally daily in divided doses',
    'Carbamazepine': '200 mg twice daily initially',
    'Levodopa/Carbidopa': '25/100 mg three times daily initially',
    'Risperidone': '2-8 mg orally daily',
    'Olanzapine': '5-20 mg orally daily',
    'Lithium': '300 mg twice daily (adjust to therapeutic levels)',
    'Clonazepam': '0.25-0.5 mg twice daily',
    'Gabapentin': '300 mg three times daily',
    'Pregabalin': '75 mg twice daily initially',
    'Omeprazole': '20 mg orally daily',
    'Ranitidine': '150 mg twice daily',
    'Simvastatin': '20-40 mg orally at bedtime',
    'Chloroquine': '500 mg weekly (malaria prophylaxis)',
    'Artemether-lumefantrine': '4 tablets twice daily for 3 days',
    'Isoniazid': '300 mg daily for 6-9 months',
    'Rifampin': '600 mg daily for 6 months',
    'Ethambutol': '15-25 mg/kg daily',
    'Pyrazinamide': '25-35 mg/kg daily',
    'Acyclovir': '400 mg three times daily for 7-10 days',
    'Valacyclovir': '1000 mg twice daily for 7 days',
    'Ganciclovir': '5 mg/kg IV twice daily',
    'Epoetin alfa': '50-100 units/kg SC three times weekly',
    'Filgrastim': '5 mcg/kg SC daily',
    'Interferon alfa': '3 million units SC three times weekly',
    'Tacrolimus': '0.1-0.15 mg/kg twice daily',
    'Cyclosporine': '5-15 mg/kg daily in divided doses',
    'Mycophenolate': '1-2 g twice daily',
    'Alendronate': '70 mg orally weekly',
    'Calcitriol': '0.25 mcg twice daily',
    'Calcium carbonate': '500-1000 mg three times daily with meals',
    'Iron sulfate': '325 mg three times daily',
    'Vitamin B12': '1000 mcg IM monthly',
    'Folic acid': '5 mg daily',
    'Vitamin D3': '1000-2000 IU daily'
}

def get_medication_dosage(medication_name):
    """
    Retrieve typical adult dosage information for a medication.
    Disclaimer: Dosage may vary based on individual factors. Always consult a healthcare professional.
    """
    # Handle variations in medication names
    medication_lower = medication_name.lower()
    for med_name, dosage in MEDICATION_DOSAGE.items():
        if medication_lower in med_name.lower() or med_name.lower() in medication_lower:
            return dosage
    return 'Consult healthcare provider for dosage information'

# -----------------------------------------
# Comprehensive Disease Database
# -----------------------------------------

DISEASE_DATABASE = {
    "Acne": {
        "description": "A common skin condition that occurs when hair follicles are clogged with oil and dead skin cells, causing pimples, blackheads, and whiteheads.",
        "symptoms": ["Pimples", "Blackheads", "Whiteheads", "Papules", "Pustules", "Cysts", "Nodules", "Scarring"],
        "risk_factors": ["Adolescence", "Hormonal changes", "Genetics", "Certain medications", "Stress", "Diet high in refined carbs", "Cosmetic products"],
        "treatment": ["Topical treatments", "Oral antibiotics", "Hormonal therapy", "Isotretinoin for severe cases", "Light therapy", "Chemical peels"],
        "prescription": ["Tretinoin", "Benzoyl peroxide", "Clindamycin", "Doxycycline", "Isotretinoin", "Spironolactone"]
    },
    
    "Allergic Rhinitis": {
        "description": "An allergic reaction causing inflammation of the nasal passages, commonly known as hay fever.",
        "symptoms": ["Runny nose", "Sneezing", "Nasal congestion", "Itchy nose", "Watery eyes", "Post-nasal drip", "Fatigue"],
        "risk_factors": ["Family history of allergies", "Exposure to allergens", "Having asthma", "Environmental factors", "Pollution exposure"],
        "treatment": ["Avoid allergens", "Antihistamines", "Nasal corticosteroids", "Decongestants", "Immunotherapy", "Saline irrigation"],
        "prescription": ["Cetirizine", "Loratadine", "Fluticasone nasal spray", "Montelukast", "Immunotherapy injections", "Azelastine"]
    },
    
    "Alzheimer's Disease": {
        "description": "A progressive neurological disorder that causes brain cells to degenerate and die, leading to memory loss and cognitive decline.",
        "symptoms": ["Memory loss", "Confusion", "Difficulty concentrating", "Changes in personality", "Problems with language", "Disorientation", "Behavioral changes"],
        "risk_factors": ["Advanced age", "Family history", "APOE gene", "Down syndrome", "Head trauma", "Cardiovascular disease", "Diabetes"],
        "treatment": ["Cholinesterase inhibitors", "Memantine", "Lifestyle modifications", "Cognitive stimulation", "Support services", "Environmental modifications"],
        "prescription": ["Donepezil", "Rivastigmine", "Galantamine", "Memantine", "Combination therapy", "Aducanumab"]
    },
    
    "Anemia": {
        "description": "A condition where the body lacks enough healthy red blood cells to carry adequate oxygen to tissues.",
        "symptoms": ["Fatigue", "Weakness", "Pale skin", "Cold hands and feet", "Brittle nails", "Shortness of breath", "Dizziness"],
        "risk_factors": ["Poor diet", "Intestinal disorders", "Menstruation", "Pregnancy", "Chronic diseases", "Family history", "Blood loss"],
        "treatment": ["Iron supplements", "Dietary changes", "Treat underlying cause", "Blood transfusion in severe cases", "Vitamin supplements"],
        "prescription": ["Iron sulfate", "Iron gluconate", "Vitamin B12 injections", "Folic acid supplements", "Epoetin alfa", "Ferrous fumarate"]
    },
    
    "Anxiety Disorders": {
        "description": "A group of mental health conditions characterized by excessive worry, fear, and nervousness.",
        "symptoms": ["Excessive worry", "Restlessness", "Fatigue", "Difficulty concentrating", "Irritability", "Sleep disturbances", "Physical symptoms", "Panic attacks"],
        "risk_factors": ["Genetics", "Brain chemistry", "Personality", "Life events", "Trauma", "Stress", "Other mental health disorders", "Substance abuse"],
        "treatment": ["Cognitive behavioral therapy", "Exposure therapy", "Medications", "Lifestyle changes", "Relaxation techniques", "Support groups"],
        "prescription": ["Sertraline", "Escitalopram", "Lorazepam", "Alprazolam", "Buspirone", "Paroxetine", "Venlafaxine"]
    },
    
    "Appendicitis": {
        "description": "Inflammation of the appendix, a small pouch attached to the large intestine.",
        "symptoms": ["Abdominal pain starting near navel", "Loss of appetite", "Nausea and vomiting", "Low-grade fever", "Constipation or diarrhea", "Abdominal swelling"],
        "risk_factors": ["Age 10-30", "Male gender", "Family history", "Certain infections", "Inflammatory bowel disease"],
        "treatment": ["Surgical removal (appendectomy)", "Antibiotics", "Pain management", "IV fluids", "Laparoscopic surgery"],
        "prescription": ["Morphine for pain", "Cefoxitin", "Metronidazole", "Anti-nausea medications", "Post-operative antibiotics"]
    },
    
    "Asthma": {
        "description": "A chronic respiratory condition where airways become inflamed, narrow, and produce extra mucus.",
        "symptoms": ["Shortness of breath", "Chest tightness", "Wheezing", "Coughing", "Difficulty breathing", "Mucus production"],
        "risk_factors": ["Family history", "Allergies", "Respiratory infections", "Exposure to irritants", "Obesity", "Smoking", "Air pollution"],
        "treatment": ["Bronchodilators", "Anti-inflammatory medications", "Allergy medications", "Immunotherapy", "Lifestyle changes", "Trigger avoidance"],
        "prescription": ["Albuterol inhaler", "Fluticasone", "Montelukast", "Prednisone", "Long-acting beta agonists", "Ipratropium"]
    },
    
    "Atherosclerosis": {
        "description": "A condition where arteries become narrowed and hardened due to buildup of plaque.",
        "symptoms": ["Chest pain", "Shortness of breath", "Fatigue", "Weakness", "Confusion if affecting brain arteries", "Leg pain with walking"],
        "risk_factors": ["High cholesterol", "High blood pressure", "Smoking", "Diabetes", "Obesity", "Sedentary lifestyle", "Age", "Family history"],
        "treatment": ["Lifestyle changes", "Cholesterol-lowering medications", "Blood pressure medications", "Blood thinners", "Surgical procedures", "Angioplasty"],
        "prescription": ["Atorvastatin", "Metoprolol", "Aspirin", "Clopidogrel", "ACE inhibitors", "Calcium channel blockers"]
    },
    
    "Autism Spectrum Disorder (ASD)": {
        "description": "A developmental disorder affecting communication, behavior, and social interaction.",
        "symptoms": ["Social communication difficulties", "Repetitive behaviors", "Restricted interests", "Sensory sensitivities", "Delayed speech", "Social challenges"],
        "risk_factors": ["Genetics", "Advanced parental age", "Premature birth", "Environmental factors", "Multiple births"],
        "treatment": ["Behavioral therapy", "Speech therapy", "Occupational therapy", "Educational interventions", "Medications for associated conditions", "Family support"],
        "prescription": ["Risperidone for irritability", "Aripiprazole", "Medications for ADHD symptoms", "Anti-anxiety medications if needed"]
    },
    
    "Bipolar Disorder": {
        "description": "A mental health condition causing extreme mood swings including emotional highs (mania) and lows (depression).",
        "symptoms": ["Manic episodes", "Depressive episodes", "Mood swings", "Sleep disturbances", "Energy changes", "Cognitive issues", "Psychosis"],
        "risk_factors": ["Genetics", "Brain structure", "Environmental factors", "Stress", "Drug or alcohol abuse", "Traumatic events"],
        "treatment": ["Mood stabilizers", "Antipsychotics", "Antidepressants", "Psychotherapy", "Lifestyle changes", "Support groups"],
        "prescription": ["Lithium", "Valproic acid", "Lamotrigine", "Quetiapine", "Olanzapine", "Aripiprazole"]
    },
    
    "Bladder Cancer": {
        "description": "Cancer that begins in the cells of the bladder, most commonly urothelial carcinoma.",
        "symptoms": ["Blood in urine", "Frequent urination", "Painful urination", "Back or pelvic pain", "Weight loss", "Bone pain"],
        "risk_factors": ["Smoking", "Chemical exposure", "Age", "Gender (more common in men)", "Chronic bladder inflammation", "Family history"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Immunotherapy", "Targeted therapy", "Intravesical therapy"],
        "prescription": ["Cisplatin", "Carboplatin", "Gemcitabine", "Pembrolizumab", "BCG therapy", "Mitomycin C"]
    },
    
    "Brain Tumor": {
        "description": "An abnormal growth of cells within the brain or central spinal canal.",
        "symptoms": ["Headaches", "Seizures", "Vision problems", "Hearing problems", "Balance problems", "Speech difficulties", "Cognitive changes"],
        "risk_factors": ["Age", "Radiation exposure", "Family history", "Immune system disorders", "Genetic syndromes"],
        "treatment": ["Surgery", "Radiation therapy", "Chemotherapy", "Targeted drug therapy", "Supportive care", "Steroids"],
        "prescription": ["Temozolomide", "Bevacizumab", "Dexamethasone", "Anti-seizure medications", "Pain medications", "Carmustine"]
    },
    
    "Breast Cancer": {
        "description": "Cancer that forms in the tissues of the breast, most commonly in the ducts or lobules.",
        "symptoms": ["Breast lump", "Change in breast shape", "Dimpling of skin", "Nipple discharge", "Redness or pitting", "Breast pain"],
        "risk_factors": ["Gender", "Age", "Family history", "BRCA gene mutations", "Hormone exposure", "Lifestyle factors", "Radiation exposure"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Hormone therapy", "Targeted therapy", "Immunotherapy"],
        "prescription": ["Tamoxifen", "Aromatase inhibitors", "Trastuzumab", "Chemotherapy regimens", "Fulvestrant", "Pertuzumab"]
    },
    
    "Bronchitis": {
        "description": "Inflammation of the lining of the bronchial tubes that carry air to and from the lungs.",
        "symptoms": ["Persistent cough", "Production of mucus", "Fatigue", "Shortness of breath", "Slight fever", "Chest discomfort"],
        "risk_factors": ["Smoking", "Air pollution", "Respiratory infections", "Gastric reflux", "Compromised immune system", "Age"],
        "treatment": ["Rest", "Fluids", "Cough suppressants", "Bronchodilators", "Anti-inflammatory medications", "Antibiotics if bacterial"],
        "prescription": ["Albuterol", "Prednisone", "Dextromethorphan", "Guaifenesin", "Azithromycin if bacterial", "Codeine"]
    },
    
    "Cataracts": {
        "description": "Clouding of the lens in the eye which leads to a decrease in vision.",
        "symptoms": ["Cloudy vision", "Difficulty seeing at night", "Light sensitivity", "Seeing halos", "Fading colors", "Double vision"],
        "risk_factors": ["Aging", "Diabetes", "Smoking", "Alcohol use", "Prolonged sun exposure", "Steroid use", "Eye injuries"],
        "treatment": ["Surgery to replace lens", "Stronger eyeglasses", "Anti-glare sunglasses", "Magnifying lenses", "Better lighting"],
        "prescription": ["Eye drops before surgery", "Post-operative antibiotics", "Anti-inflammatory drops", "Dilating drops", "Artificial tears"]
    },
    
    "Cerebral Palsy": {
        "description": "A group of disorders affecting movement, posture, and muscle tone due to brain damage before or during birth.",
        "symptoms": ["Movement difficulties", "Posture problems", "Muscle stiffness", "Involuntary movements", "Balance issues", "Speech problems"],
        "risk_factors": ["Premature birth", "Low birth weight", "Multiple births", "Maternal infections", "Birth complications", "Brain infections"],
        "treatment": ["Physical therapy", "Occupational therapy", "Speech therapy", "Medications", "Surgery", "Assistive devices"],
        "prescription": ["Baclofen", "Botulinum toxin injections", "Diazepam", "Anti-seizure medications if needed", "Muscle relaxants"]
    },
    
    "Chickenpox": {
        "description": "A highly contagious viral infection caused by the varicella-zoster virus.",
        "symptoms": ["Itchy rash", "Fever", "Headache", "Tiredness", "Loss of appetite", "Red spots that become blisters"],
        "risk_factors": ["Not being vaccinated", "Age under 12", "Compromised immune system", "Pregnancy", "Close contact with infected persons"],
        "treatment": ["Supportive care", "Antiviral medications", "Antihistamines", "Cool baths", "Rest", "Calamine lotion"],
        "prescription": ["Acyclovir", "Calamine lotion", "Antihistamines (diphenhydramine)", "Acetaminophen for fever", "Valacyclovir"]
    },
    
    "Cholecystitis": {
        "description": "Inflammation of the gallbladder, usually caused by gallstones blocking the ducts.",
        "symptoms": ["Severe abdominal pain", "Nausea and vomiting", "Fever", "Tenderness over abdomen", "Bloating", "Jaundice"],
        "risk_factors": ["Gallstones", "Female gender", "Age over 40", "Obesity", "Pregnancy", "Certain medications", "Diabetes"],
        "treatment": ["Surgery (cholecystectomy)", "Antibiotics", "Pain management", "Dietary changes", "IV fluids"],
        "prescription": ["Morphine for pain", "Ciprofloxacin", "Metronidazole", "Anti-nausea medications", "Ursodiol"]
    },
    
    "Cholera": {
        "description": "An acute diarrheal infection caused by ingestion of contaminated food or water with Vibrio cholerae.",
        "symptoms": ["Watery diarrhea", "Vomiting", "Dehydration", "Electrolyte imbalance", "Muscle cramps", "Low blood pressure"],
        "risk_factors": ["Poor sanitation", "Contaminated water", "Travel to endemic areas", "Compromised immunity", "Living in crowded conditions"],
        "treatment": ["Oral rehydration therapy", "IV fluids", "Antibiotics", "Electrolyte replacement", "Zinc supplements"],
        "prescription": ["Oral rehydration salts", "Doxycycline", "Azithromycin", "IV fluid replacement", "Zinc sulfate"]
    },
    
    "Chronic Kidney Disease": {
        "description": "Long-term kidney damage where kidneys can't filter blood as well as they should.",
        "symptoms": ["Fatigue", "Swelling", "Changes in urination", "Nausea", "Loss of appetite", "Sleep problems", "Muscle cramps"],
        "risk_factors": ["Diabetes", "High blood pressure", "Heart disease", "Smoking", "Obesity", "Family history", "Age"],
        "treatment": ["Blood pressure control", "Diabetes management", "Dietary changes", "Medications", "Dialysis", "Kidney transplant"],
        "prescription": ["ACE inhibitors", "Phosphate binders", "Erythropoietin", "Iron supplements", "Calcium supplements", "Diuretics"]
    },
    
    "Chronic Obstructive Pulmonary Disease (COPD)": {
        "description": "A group of lung diseases that block airflow and make it difficult to breathe.",
        "symptoms": ["Shortness of breath", "Chronic cough", "Mucus production", "Wheezing", "Chest tightness", "Fatigue"],
        "risk_factors": ["Smoking", "Air pollution", "Chemical exposure", "Genetics", "Respiratory infections", "Age"],
        "treatment": ["Bronchodilators", "Inhaled steroids", "Oxygen therapy", "Pulmonary rehabilitation", "Surgery", "Lifestyle changes"],
        "prescription": ["Tiotropium", "Albuterol", "Fluticasone", "Roflumilast", "Oxygen therapy", "Salmeterol"]
    },
    
    "Cirrhosis": {
        "description": "Scarring of the liver caused by long-term liver damage, leading to liver dysfunction.",
        "symptoms": ["Fatigue", "Easy bleeding", "Swelling", "Weight loss", "Nausea", "Confusion", "Yellow skin"],
        "risk_factors": ["Chronic alcohol abuse", "Hepatitis B and C", "Fatty liver disease", "Autoimmune disease", "Genetic disorders"],
        "treatment": ["Treat underlying cause", "Lifestyle changes", "Medications", "Liver transplant", "Paracentesis"],
        "prescription": ["Lactulose", "Diuretics", "Beta-blockers", "Proton pump inhibitors", "Ribavirin if hepatitis C", "Ursodiol"]
    },
    
    "Colorectal Cancer": {
        "description": "Cancer that starts in the colon or rectum, often beginning as small polyps.",
        "symptoms": ["Changes in bowel habits", "Blood in stool", "Abdominal discomfort", "Weight loss", "Fatigue", "Iron deficiency anemia"],
        "risk_factors": ["Age", "Family history", "Personal history of polyps", "Inflammatory bowel disease", "Diet", "Smoking", "Obesity"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Targeted therapy", "Immunotherapy", "Palliative care"],
        "prescription": ["5-Fluorouracil", "Oxaliplatin", "Bevacizumab", "Cetuximab", "Pembrolizumab", "Capecitabine"]
    },
    
    "Common Cold": {
        "description": "A viral infection of the upper respiratory tract, most commonly caused by rhinoviruses.",
        "symptoms": ["Runny nose", "Stuffy nose", "Sneezing", "Cough", "Sore throat", "Mild headache", "Low-grade fever"],
        "risk_factors": ["Exposure to viruses", "Weakened immune system", "Age", "Season", "Close contact with infected persons", "Stress"],
        "treatment": ["Rest", "Fluids", "Over-the-counter medications", "Throat lozenges", "Humidifier", "Warm saltwater gargle"],
        "prescription": ["Decongestants", "Antihistamines", "Cough suppressants", "Pain relievers", "No antibiotics needed", "Throat sprays"]
    },
    
    "Conjunctivitis (Pink Eye)": {
        "description": "Inflammation of the thin layer of tissue that covers the white part of the eye and inside of eyelids.",
        "symptoms": ["Red or pink eye", "Itching", "Tearing", "Discharge", "Crusting", "Blurred vision"],
        "risk_factors": ["Viral or bacterial infection", "Allergies", "Chemical exposure", "Contact lens use", "Newborn exposure"],
        "treatment": ["Antibiotic eye drops", "Antiviral medications", "Allergy medications", "Supportive care", "Warm compresses"],
        "prescription": ["Erythromycin ointment", "Ciprofloxacin drops", "Antihistamine drops", "Steroid drops if severe", "Artificial tears"]
    },
    
    "Coronary Artery Disease": {
        "description": "Narrowing or blockage of coronary arteries due to plaque buildup, reducing blood flow to the heart.",
        "symptoms": ["Chest pain", "Shortness of breath", "Heart palpitations", "Weakness", "Dizziness", "Nausea"],
        "risk_factors": ["High cholesterol", "High blood pressure", "Smoking", "Diabetes", "Obesity", "Sedentary lifestyle", "Age", "Family history"],
        "treatment": ["Lifestyle changes", "Medications", "Angioplasty", "Stent placement", "Bypass surgery", "Cardiac rehabilitation"],
        "prescription": ["Aspirin", "Statins", "Beta-blockers", "ACE inhibitors", "Nitroglycerin", "Calcium channel blockers"]
    },
    
    "Crohn's Disease": {
        "description": "A type of inflammatory bowel disease causing inflammation in the digestive tract.",
        "symptoms": ["Diarrhea", "Abdominal pain", "Weight loss", "Fatigue", "Blood in stool", "Reduced appetite"],
        "risk_factors": ["Genetics", "Immune system", "Environmental factors", "Smoking", "Age", "Ethnicity"],
        "treatment": ["Anti-inflammatory drugs", "Immune suppressants", "Antibiotics", "Nutritional therapy", "Surgery", "Biologics"],
        "prescription": ["Sulfasalazine", "Prednisone", "Azathioprine", "Infliximab", "Metronidazole", "Adalimumab"]
    },
    
    "Cystic Fibrosis": {
        "description": "An inherited disorder causing severe damage to lungs, digestive system, and other organs.",
        "symptoms": ["Persistent cough", "Lung infections", "Poor growth", "Salty-tasting skin", "Digestive problems", "Thick mucus"],
        "risk_factors": ["Genetic mutation (both parents must be carriers)", "Family history", "Ethnicity"],
        "treatment": ["Airway clearance", "Medications", "Nutritional support", "Exercise", "Lung transplant", "Gene therapy"],
        "prescription": ["Pancreatic enzymes", "Bronchodilators", "Antibiotics", "Anti-inflammatory drugs", "Mucolytics", "CFTR modulators"]
    },
    
    "Dementia": {
        "description": "A general term for decline in mental ability severe enough to interfere with daily life.",
        "symptoms": ["Memory loss", "Confusion", "Difficulty communicating", "Poor judgment", "Personality changes", "Disorientation"],
        "risk_factors": ["Age", "Genetics", "Head trauma", "Cardiovascular disease", "Diabetes", "Smoking", "Depression"],
        "treatment": ["Medications", "Cognitive training", "Physical activity", "Social engagement", "Environmental modifications", "Support services"],
        "prescription": ["Donepezil", "Memantine", "Rivastigmine", "Galantamine", "Antidepressants if needed", "Sleep medications"]
    },
    
    "Dengue Fever": {
        "description": "A mosquito-borne viral infection common in tropical and subtropical areas.",
        "symptoms": ["High fever", "Severe headache", "Eye pain", "Muscle aches", "Nausea", "Skin rash"],
        "risk_factors": ["Travel to endemic areas", "Living in tropical areas", "Previous dengue infection", "Mosquito exposure", "Rainy season"],
        "treatment": ["Supportive care", "Fluid replacement", "Pain relief", "Monitor for complications", "Platelet monitoring"],
        "prescription": ["Paracetamol for fever", "Oral rehydration salts", "IV fluids if needed", "Avoid aspirin", "Platelet transfusion if severe"]
    },
    
    "Depression": {
        "description": "A common mental health disorder characterized by persistent feelings of sadness and loss of interest.",
        "symptoms": ["Persistent sadness", "Loss of interest", "Fatigue", "Sleep changes", "Appetite changes", "Feelings of worthlessness"],
        "risk_factors": ["Genetics", "Brain chemistry", "Life events", "Medical conditions", "Medications", "Substance abuse", "Personality"],
        "treatment": ["Psychotherapy", "Antidepressant medications", "Lifestyle changes", "Support groups", "ECT in severe cases"],
        "prescription": ["Sertraline", "Fluoxetine", "Escitalopram", "Venlafaxine", "Bupropion", "Mirtazapine"]
    },
    
    "Diabetes": {
        "description": "A group of metabolic disorders characterized by high blood sugar levels.",
        "symptoms": ["Frequent urination", "Excessive thirst", "Extreme hunger", "Unexplained weight loss", "Fatigue", "Blurred vision"],
        "risk_factors": ["Genetics", "Weight", "Physical inactivity", "Age", "High blood pressure", "Abnormal cholesterol", "Ethnicity"],
        "treatment": ["Lifestyle modifications", "Blood sugar monitoring", "Insulin", "Oral medications", "Regular check-ups", "Diet therapy"],
        "prescription": ["Metformin", "Insulin", "Glipizide", "Pioglitazone", "Liraglutide", "Empagliflozin"]
    },
    
    "Diverticulitis": {
        "description": "Inflammation or infection of small pouches (diverticula) that can form in the walls of the colon.",
        "symptoms": ["Abdominal pain", "Nausea", "Vomiting", "Fever", "Constipation or diarrhea", "Bloating"],
        "risk_factors": ["Age", "Obesity", "Smoking", "Lack of exercise", "Diet high in animal fat", "Certain medications", "Family history"],
        "treatment": ["Antibiotics", "Pain relievers", "Liquid diet", "Surgery in severe cases", "High-fiber diet"],
        "prescription": ["Ciprofloxacin", "Metronidazole", "Rifaximin", "Probiotics", "Fiber supplements", "Mesalamine"]
    },
    
    "Down Syndrome": {
        "description": "A genetic disorder caused by an extra copy of chromosome 21.",
        "symptoms": ["Intellectual disability", "Characteristic facial features", "Heart defects", "Vision problems", "Hearing problems", "Short stature"],
        "risk_factors": ["Advanced maternal age", "Being a carrier of genetic translocation", "Having had one child with Down syndrome"],
        "treatment": ["Early intervention", "Special education", "Speech therapy", "Physical therapy", "Medical care for associated conditions"],
        "prescription": ["Medications for associated conditions (heart problems, thyroid issues)", "Supplements as needed", "Thyroid medications"]
    },
    
    "Eating Disorders (Anorexia, Bulimia)": {
        "description": "Serious mental health conditions involving unhealthy eating behaviors and distorted body image.",
        "symptoms": ["Extreme weight loss", "Obsession with food and weight", "Distorted body image", "Social withdrawal", "Mood swings"],
        "risk_factors": ["Genetics", "Psychological factors", "Environmental factors", "Social pressures", "Life transitions", "Perfectionism"],
        "treatment": ["Psychotherapy", "Nutritional counseling", "Medical monitoring", "Medications", "Hospitalization if severe"],
        "prescription": ["Antidepressants (fluoxetine)", "Anti-anxiety medications", "Medications for associated conditions", "Nutritional supplements"]
    },
    
    "Ebola Virus": {
        "description": "A rare but severe viral hemorrhagic fever caused by infection with one of the Ebola virus species.",
        "symptoms": ["Fever", "Severe headache", "Muscle pain", "Weakness", "Diarrhea", "Vomiting", "Bleeding"],
        "risk_factors": ["Travel to affected areas", "Contact with infected animals", "Contact with infected persons", "Healthcare work", "Unsafe burial practices"],
        "treatment": ["Supportive care", "IV fluids", "Electrolyte balance", "Oxygen support", "Blood pressure management", "Experimental treatments"],
        "prescription": ["Inmazeb (monoclonal antibodies)", "Supportive medications", "IV fluids", "Pain management", "Antibiotics for secondary infections"]
    },
    
    "Eczema": {
        "description": "A condition that makes skin red, inflamed, and itchy, also known as atopic dermatitis.",
        "symptoms": ["Itchy skin", "Red patches", "Dry skin", "Cracked skin", "Oozing or crusting", "Thickened skin"],
        "risk_factors": ["Family history", "Allergies", "Asthma", "Environmental factors", "Stress", "Irritants", "Age"],
        "treatment": ["Moisturizers", "Topical corticosteroids", "Antihistamines", "Avoiding triggers", "Light therapy", "Immunomodulators"],
        "prescription": ["Hydrocortisone cream", "Tacrolimus", "Dupilumab", "Oral antihistamines", "Topical calcineurin inhibitors", "Crisaborole"]
    },
    
    "Endometriosis": {
        "description": "A disorder where tissue similar to the uterine lining grows outside the uterus.",
        "symptoms": ["Pelvic pain", "Painful periods", "Pain during intercourse", "Heavy bleeding", "Infertility", "Digestive issues"],
        "risk_factors": ["Age", "Never giving birth", "Short menstrual cycles", "Low body mass index", "Family history", "Uterine abnormalities"],
        "treatment": ["Pain medications", "Hormone therapy", "Surgery", "Fertility treatment", "Alternative therapies"],
        "prescription": ["NSAIDs", "Birth control pills", "GnRH agonists", "Progestins", "Aromatase inhibitors", "Danazol"]
    },
    
    "Epilepsy": {
        "description": "A neurological disorder characterized by recurrent seizures due to abnormal electrical activity in the brain.",
        "symptoms": ["Seizures", "Temporary confusion", "Staring spells", "Uncontrollable jerking", "Loss of consciousness", "Psychic symptoms"],
        "risk_factors": ["Age", "Family history", "Head trauma", "Stroke", "Brain infections", "Prenatal injury", "Developmental disorders"],
        "treatment": ["Anti-seizure medications", "Surgery", "Vagus nerve stimulation", "Ketogenic diet", "Deep brain stimulation"],
        "prescription": ["Phenytoin", "Carbamazepine", "Valproic acid", "Levetiracetam", "Lamotrigine", "Topiramate"]
    },
    
    "Esophageal Cancer": {
        "description": "Cancer that occurs in the esophagus, the tube that carries food from throat to stomach.",
        "symptoms": ["Difficulty swallowing", "Weight loss", "Chest pain", "Hoarseness", "Chronic cough", "Heartburn"],
        "risk_factors": ["Tobacco use", "Heavy alcohol use", "Barrett's esophagus", "Obesity", "Age", "Gender", "GERD"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Targeted therapy", "Immunotherapy", "Palliative care"],
        "prescription": ["Cisplatin", "5-Fluorouracil", "Paclitaxel", "Pembrolizumab", "Trastuzumab", "Carboplatin"]
    },
    
    "Fibromyalgia": {
        "description": "A disorder characterized by widespread musculoskeletal pain accompanied by fatigue and sleep issues.",
        "symptoms": ["Widespread pain", "Fatigue", "Sleep disturbances", "Cognitive difficulties", "Depression", "Headaches"],
        "risk_factors": ["Gender (more common in women)", "Age", "Family history", "Other disorders", "Physical or emotional trauma"],
        "treatment": ["Pain relievers", "Antidepressants", "Anti-seizure drugs", "Therapy", "Exercise", "Stress management"],
        "prescription": ["Pregabalin", "Duloxetine", "Milnacipran", "Gabapentin", "Tramadol", "Cyclobenzaprine"]
    },
    
    "Gastroenteritis": {
        "description": "Inflammation of the lining of intestines caused by virus, bacteria or parasites, often called stomach flu.",
        "symptoms": ["Diarrhea", "Nausea", "Vomiting", "Stomach cramps", "Fever", "Headache", "Muscle aches"],
        "risk_factors": ["Contaminated food or water", "Close contact with infected person", "Unwashed hands", "Compromised immune system"],
        "treatment": ["Rest", "Hydration", "Bland diet", "Probiotics", "Medications for symptoms", "Electrolyte replacement"],
        "prescription": ["Oral rehydration salts", "Ondansetron", "Loperamide", "Probiotics", "Antibiotics if bacterial", "Zinc supplements"]
    },
    
    "Glaucoma": {
        "description": "A group of eye conditions that damage the optic nerve, often due to abnormally high eye pressure.",
        "symptoms": ["Gradual loss of peripheral vision", "Tunnel vision", "Severe eye pain", "Nausea", "Blurred vision", "Halos around lights"],
        "risk_factors": ["Age", "Elevated eye pressure", "Family history", "Medical conditions", "Eye anatomy", "Corticosteroid use"],
        "treatment": ["Eye drops", "Oral medications", "Laser treatment", "Surgery", "Regular monitoring", "Lifestyle changes"],
        "prescription": ["Timolol", "Latanoprost", "Brimonidine", "Dorzolamide", "Acetazolamide", "Travoprost"]
    },
    
    "Gout": {
        "description": "A form of arthritis caused by excess uric acid in the bloodstream leading to crystal formation in joints.",
        "symptoms": ["Intense joint pain", "Lingering discomfort", "Inflammation", "Redness", "Limited range of motion", "Tophi formation"],
        "risk_factors": ["Diet high in purines", "Obesity", "Medical conditions", "Medications", "Family history", "Age and sex"],
        "treatment": ["NSAIDs", "Colchicine", "Corticosteroids", "Uric acid-lowering drugs", "Lifestyle changes", "Dietary modifications"],
        "prescription": ["Allopurinol", "Colchicine", "Probenecid", "Febuxostat", "Indomethacin", "Prednisolone"]
    },
    
    "HIV/AIDS": {
        "description": "Human immunodeficiency virus (HIV) attacks the immune system, and AIDS is the late stage of HIV infection.",
        "symptoms": ["Flu-like symptoms initially", "Weight loss", "Fever", "Diarrhea", "Opportunistic infections", "Certain cancers"],
        "risk_factors": ["Unprotected sex", "Multiple sexual partners", "Drug use", "Blood transfusions", "Mother to child transmission"],
        "treatment": ["Antiretroviral therapy", "Preventive medications", "Treatment of opportunistic infections", "Supportive care", "Regular monitoring"],
        "prescription": ["Efavirenz", "Tenofovir", "Emtricitabine", "Raltegravir", "Ritonavir", "Darunavir"]
    },
    
    "Hemophilia": {
        "description": "A rare disorder where blood doesn't clot normally due to lack of blood-clotting proteins.",
        "symptoms": ["Excessive bleeding", "Easy bruising", "Pain and swelling of joints", "Blood in urine or stool", "Nosebleeds"],
        "risk_factors": ["Inherited genetic disorder", "Family history", "Male gender (X-linked inheritance)"],
        "treatment": ["Clotting factor concentrates", "Desmopressin", "Antifibrinolytic drugs", "Physical therapy", "Gene therapy"],
        "prescription": ["Factor VIII concentrates", "Factor IX concentrates", "Desmopressin", "Aminocaproic acid", "Tranexamic acid"]
    },
    
    "Hemorrhoids": {
        "description": "Swollen veins in the lower part of the rectum and anus, similar to varicose veins.",
        "symptoms": ["Bleeding during bowel movements", "Itching or irritation", "Pain or discomfort", "Swelling", "A lump near the anus"],
        "risk_factors": ["Straining during bowel movements", "Sitting for long periods", "Obesity", "Pregnancy", "Low-fiber diet", "Age"],
        "treatment": ["High-fiber diet", "Topical treatments", "Pain relievers", "Sitz baths", "Surgery if severe", "Rubber band ligation"],
        "prescription": ["Hemorrhoid creams", "Suppositories", "Stool softeners", "Pain relievers", "Topical corticosteroids", "Preparation H"]
    },
    
    "Hepatitis": {
        "description": "Inflammation of the liver, most commonly caused by viral infection but can be due to other factors.",
        "symptoms": ["Fatigue", "Flu-like symptoms", "Dark urine", "Pale stool", "Abdominal pain", "Yellowing of skin and eyes"],
        "risk_factors": ["Viral infections", "Heavy alcohol use", "Toxins", "Medications", "Autoimmune diseases", "Contaminated needles"],
        "treatment": ["Rest", "Avoid alcohol", "Antiviral medications", "Interferon", "Liver transplant in severe cases", "Supportive care"],
        "prescription": ["Interferons", "Ribavirin", "Direct-acting antivirals", "Hepatitis B immunoglobulin", "Lamivudine"]
    },
    
    "Hepatitis B": {
        "description": "A serious liver infection caused by the hepatitis B virus that can become chronic.",
        "symptoms": ["Abdominal pain", "Dark urine", "Fever", "Joint pain", "Loss of appetite", "Nausea", "Jaundice"],
        "risk_factors": ["Unprotected sex", "Sharing needles", "Mother to child transmission", "Contact with infected blood", "Healthcare exposure"],
        "treatment": ["Antiviral medications", "Interferon injections", "Liver monitoring", "Liver transplant if needed", "Regular follow-up"],
        "prescription": ["Entecavir", "Tenofovir", "Interferon alfa", "Adefovir", "Telbivudine", "Lamivudine"]
    },
    
    "Hyperglycemia": {
        "description": "High blood glucose levels, often associated with diabetes mellitus.",
        "symptoms": ["Frequent urination", "Increased thirst", "Blurred vision", "Fatigue", "Headache", "Difficulty concentrating"],
        "risk_factors": ["Diabetes", "Stress", "Illness", "Medications", "Inactivity", "Poor diet", "Infection"],
        "treatment": ["Insulin", "Blood glucose monitoring", "Dietary changes", "Exercise", "Medication adjustment", "Hydration"],
        "prescription": ["Insulin", "Metformin", "Sulfonylureas", "SGLT2 inhibitors", "DPP-4 inhibitors", "GLP-1 agonists"]
    },
    
    "Hypertension": {
        "description": "High blood pressure, a condition where the force of blood against artery walls is consistently too high.",
        "symptoms": ["Usually no symptoms", "Severe cases may cause headaches", "Shortness of breath", "Nosebleeds", "Dizziness"],
        "risk_factors": ["Age", "Race", "Family history", "Being overweight", "Lack of physical activity", "Tobacco use", "High sodium diet"],
        "treatment": ["Lifestyle changes", "Diuretics", "ACE inhibitors", "Calcium channel blockers", "Beta-blockers", "ARBs"],
        "prescription": ["Lisinopril", "Amlodipine", "Hydrochlorothiazide", "Metoprolol", "Losartan", "Atenolol"]
    },
    
    "Hypertensive Heart Disease": {
        "description": "Heart conditions caused by high blood pressure, including heart failure and coronary artery disease.",
        "symptoms": ["Chest pain", "Shortness of breath", "Palpitations", "Dizziness", "Fatigue", "Swelling"],
        "risk_factors": ["Chronic hypertension", "Age", "Obesity", "Smoking", "Diabetes", "High cholesterol", "Family history"],
        "treatment": ["Blood pressure control", "Heart medications", "Lifestyle changes", "Surgery if needed", "Cardiac rehabilitation"],
        "prescription": ["ACE inhibitors", "Beta-blockers", "Diuretics", "Calcium channel blockers", "Statins", "Anticoagulants"]
    },
    
    "Hyperthyroidism": {
        "description": "A condition where the thyroid gland produces too much thyroid hormone.",
        "symptoms": ["Weight loss", "Rapid heartbeat", "Nervousness", "Tremor", "Sweating", "Changes in bowel patterns"],
        "risk_factors": ["Family history", "Being female", "Age over 60", "Other autoimmune conditions", "Smoking", "Pregnancy"],
        "treatment": ["Antithyroid medications", "Radioactive iodine", "Surgery", "Beta-blockers for symptoms", "Eye care"],
        "prescription": ["Methimazole", "Propylthiouracil", "Radioactive iodine", "Propranolol", "Atenolol", "Prednisolone"]
    },
    
    "Hypoglycemia": {
        "description": "A condition characterized by abnormally low blood glucose levels.",
        "symptoms": ["Shakiness", "Dizziness", "Sweating", "Hunger", "Irritability", "Confusion", "Blurred vision"],
        "risk_factors": ["Diabetes medications", "Not eating enough", "Drinking alcohol", "Serious illness", "Hormone deficiencies", "Critical illness"],
        "treatment": ["Immediate glucose intake", "Glucagon injection", "Adjust medications", "Dietary changes", "Frequent monitoring"],
        "prescription": ["Glucose tablets", "Glucagon emergency kit", "Diazoxide", "Octreotide", "Continuous glucose monitoring"]
    },
    
    "Hypothyroidism": {
        "description": "A condition where the thyroid gland doesn't produce enough thyroid hormone.",
        "symptoms": ["Fatigue", "Weight gain", "Cold intolerance", "Constipation", "Dry skin", "Hair loss", "Depression"],
        "risk_factors": ["Being female", "Age over 60", "Family history", "Autoimmune disease", "Radiation therapy", "Certain medications"],
        "treatment": ["Thyroid hormone replacement therapy", "Regular monitoring", "Lifestyle changes", "Dietary supplements"],
        "prescription": ["Levothyroxine", "Liothyronine", "Armour thyroid", "Regular blood tests for monitoring", "Calcium supplements"]
    },
    
    "Influenza": {
        "description": "A contagious respiratory illness caused by influenza viruses that infect nose, throat, and sometimes lungs.",
        "symptoms": ["Fever", "Cough", "Body aches", "Headache", "Fatigue", "Chills", "Runny nose", "Sore throat"],
        "risk_factors": ["Age", "Living conditions", "Weakened immune system", "Chronic illnesses", "Pregnancy", "Obesity"],
        "treatment": ["Antiviral medications", "Rest", "Fluids", "Pain relievers", "Cough suppressants", "Vaccination"],
        "prescription": ["Oseltamivir (Tamiflu)", "Zanamivir", "Peramivir", "Baloxavir", "Supportive medications", "Influenza vaccine"]
    },
    
    "Kidney Cancer": {
        "description": "Cancer that begins in the kidneys, most commonly renal cell carcinoma.",
        "symptoms": ["Blood in urine", "Low back pain", "A mass or lump", "Weight loss", "Fatigue", "Intermittent fever"],
        "risk_factors": ["Smoking", "Obesity", "High blood pressure", "Family history", "Certain genetic syndromes", "Kidney disease", "Age"],
        "treatment": ["Surgery", "Targeted therapy", "Immunotherapy", "Radiation therapy", "Chemotherapy", "Clinical trials"],
        "prescription": ["Sunitinib", "Pazopanib", "Nivolumab", "Pembrolizumab", "Everolimus", "Cabozantinib"]
    },
    
    "Kidney Disease": {
        "description": "Conditions that affect the kidneys' ability to filter waste and excess water from blood.",
        "symptoms": ["Changes in urination", "Swelling", "Fatigue", "Nausea", "Loss of appetite", "Sleep problems"],
        "risk_factors": ["Diabetes", "High blood pressure", "Heart disease", "Smoking", "Obesity", "Family history", "Age"],
        "treatment": ["Blood pressure control", "Blood sugar management", "Dietary changes", "Medications", "Dialysis", "Transplant"],
        "prescription": ["ACE inhibitors", "ARBs", "Diuretics", "Phosphate binders", "EPO injections", "Iron supplements"]
    },
    
    "Klinefelter Syndrome": {
        "description": "A genetic condition affecting males who are born with an extra X chromosome.",
        "symptoms": ["Small testicles", "Low testosterone", "Reduced muscle mass", "Breast enlargement", "Tall stature", "Learning difficulties"],
        "risk_factors": ["Random genetic error during cell division", "Advanced maternal age"],
        "treatment": ["Testosterone replacement therapy", "Speech therapy", "Physical therapy", "Educational support", "Fertility treatments"],
        "prescription": ["Testosterone injections", "Testosterone gels", "Testosterone patches", "Fertility medications"]
    },
    
    "Liver Cancer": {
        "description": "Cancer that begins in the cells of the liver, most commonly hepatocellular carcinoma.",
        "symptoms": ["Weight loss", "Upper abdominal pain", "Nausea and vomiting", "Weakness", "Abdominal swelling", "Jaundice"],
        "risk_factors": ["Chronic hepatitis B or C", "Cirrhosis", "Alcohol abuse", "Fatty liver disease", "Diabetes", "Obesity"],
        "treatment": ["Surgery", "Liver transplant", "Ablation procedures", "Chemotherapy", "Radiation therapy", "Targeted therapy"],
        "prescription": ["Sorafenib", "Lenvatinib", "Regorafenib", "Nivolumab", "Pembrolizumab", "Atezolizumab"]
    },
    
    "Liver Disease": {
        "description": "Various conditions affecting the liver including hepatitis, cirrhosis, and fatty liver disease.",
        "symptoms": ["Yellowing of skin and eyes", "Abdominal pain and swelling", "Swelling in legs and ankles", "Itchy skin", "Dark urine"],
        "risk_factors": ["Heavy alcohol use", "Obesity", "Type 2 diabetes", "Viral hepatitis", "Medications", "Toxins"],
        "treatment": ["Lifestyle changes", "Medications", "Avoid alcohol", "Weight loss", "Liver transplant if severe", "Treatment of underlying cause"],
        "prescription": ["Ursodiol", "Vitamin supplements", "Hepatitis medications", "Immunosuppressants for autoimmune conditions", "Lactulose"]
    },
    
    "Lung Cancer": {
        "description": "Cancer that begins in the lungs, most commonly associated with smoking.",
        "symptoms": ["Persistent cough", "Coughing up blood", "Shortness of breath", "Chest pain", "Weight loss", "Bone pain"],
        "risk_factors": ["Smoking", "Secondhand smoke", "Radon exposure", "Asbestos exposure", "Family history", "Air pollution"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Targeted therapy", "Immunotherapy", "Palliative care"],
        "prescription": ["Cisplatin", "Carboplatin", "Paclitaxel", "Pembrolizumab", "Erlotinib", "Osimertinib"]
    },
    
    "Lyme Disease": {
        "description": "An infectious disease caused by bacteria transmitted through tick bites.",
        "symptoms": ["Expanding skin rash", "Fever", "Headache", "Fatigue", "Joint pain", "Muscle aches"],
        "risk_factors": ["Spending time in wooded areas", "Having pets that go outdoors", "Not removing ticks promptly", "Geographic location"],
        "treatment": ["Antibiotics", "Pain relievers", "Rest", "Tick prevention measures", "Follow-up care"],
        "prescription": ["Doxycycline", "Amoxicillin", "Cefuroxime", "Azithromycin", "Clarithromycin", "Ceftriaxone"]
    },
    
    "Lymphoma": {
        "description": "Cancer of the lymphatic system, including Hodgkin and non-Hodgkin lymphoma.",
        "symptoms": ["Swollen lymph nodes", "Fatigue", "Weight loss", "Night sweats", "Fever", "Chest pain"],
        "risk_factors": ["Age", "Gender", "Weakened immune system", "Infections", "Chemical exposure", "Family history"],
        "treatment": ["Chemotherapy", "Radiation therapy", "Immunotherapy", "Stem cell transplant", "Targeted therapy", "CAR-T therapy"],
        "prescription": ["CHOP regimen", "Rituximab", "Bendamustine", "Ibrutinib", "Venetoclax", "Brentuximab"]
    },
    
    "Malaria": {
        "description": "A mosquito-borne infectious disease caused by Plasmodium parasites.",
        "symptoms": ["Fever", "Chills", "Headache", "Nausea and vomiting", "Muscle pain", "Fatigue"],
        "risk_factors": ["Travel to endemic areas", "Living in tropical areas", "Lack of preventive measures", "Compromised immunity", "Pregnancy"],
        "treatment": ["Antimalarial medications", "Supportive care", "Prevention measures", "Hospitalization if severe"],
        "prescription": ["Chloroquine", "Artemether-lumefantrine", "Atovaquone-proguanil", "Quinine", "Doxycycline", "Mefloquine"]
    },
    
    "Marfan Syndrome": {
        "description": "A genetic disorder affecting the body's connective tissue, particularly the heart, eyes, blood vessels, and skeleton.",
        "symptoms": ["Tall and slender build", "Long arms and legs", "Heart murmurs", "Eye lens dislocation", "Stretch marks", "Joint hypermobility"],
        "risk_factors": ["Genetic mutation", "Family history", "Advanced paternal age"],
        "treatment": ["Regular monitoring", "Heart medications", "Eye care", "Activity restrictions", "Surgery if needed", "Genetic counseling"],
        "prescription": ["Beta-blockers", "ACE inhibitors", "Eye medications", "Pain management", "Calcium channel blockers"]
    },
    
    "Measles": {
        "description": "A highly contagious viral disease characterized by fever and a red rash.",
        "symptoms": ["High fever", "Cough", "Runny nose", "Red eyes", "Sore throat", "Red rash"],
        "risk_factors": ["Not being vaccinated", "Travel to areas with outbreaks", "Vitamin A deficiency", "Being under 5 or over 20", "Immunocompromised"],
        "treatment": ["Supportive care", "Vitamin A supplements", "Fever reducers", "Rest and fluids", "Isolation"],
        "prescription": ["Vitamin A", "Acetaminophen", "Ribavirin in severe cases", "Immune globulin for exposed individuals", "MMR vaccine"]
    },
    
    "Melanoma": {
        "description": "The most serious type of skin cancer developing in melanocytes (pigment-producing cells).",
        "symptoms": ["Changes in moles", "New growths", "Asymmetrical moles", "Irregular borders", "Color changes", "Diameter over 6mm"],
        "risk_factors": ["UV radiation exposure", "Fair skin", "Many moles", "Family history", "Weakened immune system", "Age"],
        "treatment": ["Surgery", "Immunotherapy", "Targeted therapy", "Chemotherapy", "Radiation therapy", "Clinical trials"],
        "prescription": ["Pembrolizumab", "Nivolumab", "Ipilimumab", "Vemurafenib", "Dabrafenib", "Trametinib"]
    },
    
    "Migraine": {
        "description": "A neurological condition characterized by intense, debilitating headaches often accompanied by other symptoms.",
        "symptoms": ["Severe headache", "Nausea", "Vomiting", "Light sensitivity", "Sound sensitivity", "Visual disturbances"],
        "risk_factors": ["Family history", "Age", "Sex (more common in women)", "Hormonal changes", "Certain foods", "Stress"],
        "treatment": ["Pain-relieving medications", "Preventive medications", "Lifestyle changes", "Trigger avoidance", "Botox injections"],
        "prescription": ["Sumatriptan", "Topiramate", "Propranolol", "Amitriptyline", "Botulinum toxin injections", "Rizatriptan"]
    },
    
    "Multiple Sclerosis": {
        "description": "A chronic disease affecting the central nervous system where the immune system attacks protective sheaths of nerve fibers.",
        "symptoms": ["Fatigue", "Difficulty walking", "Numbness or weakness", "Muscle spasms", "Vision problems", "Dizziness"],
        "risk_factors": ["Age", "Sex (more common in women)", "Family history", "Certain infections", "Race", "Climate"],
        "treatment": ["Disease-modifying therapies", "Corticosteroids", "Physical therapy", "Muscle relaxants", "Symptom management", "Rehabilitation"],
        "prescription": ["Interferon beta", "Glatiramer acetate", "Fingolimod", "Dimethyl fumarate", "Natalizumab", "Ocrelizumab"]
    },
    
    "Mumps": {
        "description": "A contagious disease caused by a virus, characterized by swelling of the salivary glands.",
        "symptoms": ["Swollen salivary glands", "Fever", "Headache", "Muscle aches", "Weakness", "Loss of appetite"],
        "risk_factors": ["Not being vaccinated", "Travel to areas with outbreaks", "Weakened immune system", "Being in crowded conditions"],
        "treatment": ["Supportive care", "Pain relievers", "Rest", "Fluids", "Soft foods", "Isolation"],
        "prescription": ["Acetaminophen", "Ibuprofen", "No specific antiviral treatment available", "MMR vaccine for prevention"]
    },
    
    "Muscular Dystrophy": {
        "description": "A group of genetic diseases causing progressive weakness and degeneration of skeletal muscles.",
        "symptoms": ["Progressive muscle weakness", "Difficulty walking", "Frequent falls", "Muscle pain", "Learning difficulties"],
        "risk_factors": ["Genetic mutations", "Family history", "Male gender (for some types)"],
        "treatment": ["Physical therapy", "Occupational therapy", "Medications", "Assistive devices", "Surgery", "Respiratory support"],
        "prescription": ["Corticosteroids", "Deflazacort", "Eteplirsen", "Ataluren", "Supportive medications", "Golodirsen"]
    },
    
    "Myocardial Infarction (Heart Attack)": {
        "description": "A serious medical emergency where blood supply to part of the heart is blocked, usually by a blood clot.",
        "symptoms": ["Chest pain", "Upper body pain", "Shortness of breath", "Nausea", "Lightheadedness", "Cold sweat"],
        "risk_factors": ["Age", "Tobacco use", "High blood pressure", "High cholesterol", "Diabetes", "Family history", "Obesity"],
        "treatment": ["Emergency medical care", "Medications", "Angioplasty", "Bypass surgery", "Cardiac rehabilitation", "Lifestyle changes"],
        "prescription": ["Aspirin", "Clopidogrel", "Beta-blockers", "ACE inhibitors", "Statins", "Anticoagulants"]
    },
    
    "Obsessive-Compulsive Disorder (OCD)": {
        "description": "A mental health condition characterized by unreasonable thoughts and fears (obsessions) that lead to compulsive behaviors.",
        "symptoms": ["Fear of contamination", "Unwanted thoughts", "Need for symmetry", "Repeated checking", "Excessive cleaning", "Counting"],
        "risk_factors": ["Family history", "Brain structure abnormalities", "Environmental factors", "Stressful life events", "Other mental health disorders"],
        "treatment": ["Cognitive behavioral therapy", "Exposure therapy", "Medications", "Deep brain stimulation", "Family therapy"],
        "prescription": ["Fluoxetine", "Fluvoxamine", "Sertraline", "Paroxetine", "Clomipramine", "Venlafaxine"]
    },
    
    "Osteoarthritis": {
        "description": "The most common form of arthritis occurring when protective cartilage on the ends of bones wears down over time.",
        "symptoms": ["Joint pain", "Stiffness", "Tenderness", "Loss of flexibility", "Grating sensation", "Bone spurs"],
        "risk_factors": ["Age", "Sex (more common in women)", "Obesity", "Joint injuries", "Repeated stress", "Genetics"],
        "treatment": ["Pain medications", "Physical therapy", "Occupational therapy", "Injections", "Surgery", "Weight management"],
        "prescription": ["Acetaminophen", "NSAIDs", "Topical pain relievers", "Corticosteroid injections", "Hyaluronic acid injections", "Duloxetine"]
    },
    
    "Osteomyelitis": {
        "description": "A bone infection usually caused by bacteria that can reach bones through the bloodstream or from nearby tissue.",
        "symptoms": ["Bone pain", "Fever", "Swelling", "Redness", "Warmth", "Drainage from infection site"],
        "risk_factors": ["Recent injury or surgery", "Circulation disorders", "Drug injection", "Weakened immune system", "Diabetes"],
        "treatment": ["Antibiotics", "Surgery", "Hyperbaric oxygen therapy", "Amputation in severe cases", "Long-term therapy"],
        "prescription": ["IV antibiotics (vancomycin, clindamycin)", "Oral antibiotics", "Pain medications", "Rifampin"]
    },
    
    "Osteoporosis": {
        "description": "A bone disease that occurs when the body loses too much bone or makes too little bone.",
        "symptoms": ["Back pain", "Loss of height", "Stooped posture", "Bone fractures", "Often no symptoms until fracture"],
        "risk_factors": ["Age", "Sex (more common in women)", "Race", "Family history", "Low calcium intake", "Sedentary lifestyle"],
        "treatment": ["Calcium and vitamin D supplements", "Exercise", "Medications", "Fall prevention", "Lifestyle changes"],
        "prescription": ["Alendronate", "Risedronate", "Ibandronate", "Denosumab", "Teriparatide", "Raloxifene"]
    },
    
    "Otitis Media (Ear Infection)": {
        "description": "Inflammation and infection of the middle ear, occurring behind the eardrum.",
        "symptoms": ["Ear pain", "Drainage from ear", "Hearing loss", "Fever", "Headache", "Loss of balance"],
        "risk_factors": ["Age (more common in children)", "Group child care", "Infant bottle feeding", "Seasonal factors", "Air quality"],
        "treatment": ["Antibiotics", "Pain medications", "Ear drops", "Surgery in chronic cases", "Observation"],
        "prescription": ["Amoxicillin", "Azithromycin", "Ceftriaxone", "Pain relievers", "Decongestants", "Ear drops"]
    },
    
    "Ovarian Cancer": {
        "description": "Cancer that begins in the ovaries, often called the 'silent killer' due to subtle early symptoms.",
        "symptoms": ["Abdominal bloating", "Pelvic or abdominal pain", "Difficulty eating", "Urinary symptoms", "Fatigue", "Weight loss"],
        "risk_factors": ["Age", "Genetic mutations (BRCA1, BRCA2)", "Family history", "Personal history of cancer", "Hormone replacement therapy"],
        "treatment": ["Surgery", "Chemotherapy", "Targeted therapy", "Hormone therapy", "Immunotherapy", "Clinical trials"],
        "prescription": ["Carboplatin", "Paclitaxel", "Bevacizumab", "Olaparib", "Niraparib", "Rucaparib"]
    },
    
    "Pancreatic Cancer": {
        "description": "Cancer that begins in the tissues of the pancreas, often diagnosed at advanced stages.",
        "symptoms": ["Abdominal pain", "Weight loss", "Jaundice", "Loss of appetite", "Nausea", "Blood clots"],
        "risk_factors": ["Smoking", "Diabetes", "Chronic pancreatitis", "Family history", "Age", "Obesity"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Targeted therapy", "Palliative care", "Clinical trials"],
        "prescription": ["Gemcitabine", "5-Fluorouracil", "Paclitaxel", "Erlotinib", "FOLFIRINOX regimen", "Nab-paclitaxel"]
    },
    
    "Pancreatitis": {
        "description": "Inflammation of the pancreas that can be acute or chronic.",
        "symptoms": ["Upper abdominal pain", "Pain radiating to back", "Nausea and vomiting", "Fever", "Rapid pulse", "Weight loss"],
        "risk_factors": ["Gallstones", "Heavy alcohol use", "Certain medications", "High triglycerides", "Infections", "Injury"],
        "treatment": ["Pain management", "IV fluids", "Fasting", "Enzyme supplements", "Surgery if needed", "Diabetes management"],
        "prescription": ["Pain medications (morphine)", "Pancreatic enzymes", "Insulin if diabetes develops", "Proton pump inhibitors", "Antibiotics"]
    },
    
    "Parkinson's Disease": {
        "description": "A progressive nervous system disorder affecting movement, characterized by tremors and stiffness.",
        "symptoms": ["Tremor", "Slowed movement", "Rigid muscles", "Impaired posture", "Loss of automatic movements", "Speech changes"],
        "risk_factors": ["Age", "Heredity", "Sex (more common in men)", "Exposure to toxins", "Head trauma"],
        "treatment": ["Medications", "Deep brain stimulation", "Physical therapy", "Occupational therapy", "Speech therapy", "Exercise"],
        "prescription": ["Levodopa", "Carbidopa", "Pramipexole", "Ropinirole", "Selegiline", "Rasagiline"]
    },
    
    "Pneumocystis Pneumonia (PCP)": {
        "description": "A serious infection caused by the fungus Pneumocystis jiroveci, often occurring in immunocompromised patients.",
        "symptoms": ["Fever", "Cough", "Difficulty breathing", "Chest pain", "Chills", "Fatigue"],
        "risk_factors": ["HIV/AIDS", "Organ transplant recipients", "Cancer patients", "Long-term corticosteroid use", "Immunosuppressive therapy"],
        "treatment": ["Anti-fungal medications", "Oxygen therapy", "Corticosteroids", "Supportive care", "Prophylaxis"],
        "prescription": ["Trimethoprim-sulfamethoxazole", "Pentamidine", "Atovaquone", "Clindamycin with primaquine", "Prednisone"]
    },
    
    "Pneumonia": {
        "description": "An infection that inflames air sacs in one or both lungs, which may fill with fluid or pus.",
        "symptoms": ["Chest pain", "Confusion", "Cough", "Fatigue", "Fever", "Lower than normal body temperature", "Nausea"],
        "risk_factors": ["Age", "Environment", "Lifestyle factors", "Chronic disease", "Weakened immune system", "Hospitalization"],
        "treatment": ["Antibiotics", "Cough medicine", "Fever reducers", "Hospitalization if severe", "Oxygen therapy"],
        "prescription": ["Azithromycin", "Clarithromycin", "Doxycycline", "Amoxicillin", "Levofloxacin", "Ceftriaxone"]
    },
    
    "Pneumothorax": {
        "description": "A collapsed lung occurs when air leaks into the space between lung and chest wall.",
        "symptoms": ["Sudden chest pain", "Shortness of breath", "Rapid heart rate", "Fatigue", "Dry cough"],
        "risk_factors": ["Sex (more common in men)", "Age", "Smoking", "Genetics", "Lung disease", "Mechanical ventilation"],
        "treatment": ["Observation", "Needle aspiration", "Chest tube insertion", "Surgery", "Oxygen therapy"],
        "prescription": ["Pain medications", "Oxygen therapy", "No specific medications - mainly procedural treatment", "Antibiotics if infection"]
    },
    
    "Polio": {
        "description": "A contagious viral illness that can cause paralysis, breathing problems, and death.",
        "symptoms": ["Fever", "Sore throat", "Headache", "Vomiting", "Fatigue", "Back pain", "Muscle weakness"],
        "risk_factors": ["Not being vaccinated", "Travel to areas with polio", "Compromised immune system", "Pregnancy", "Age"],
        "treatment": ["Supportive care", "Pain management", "Physical therapy", "Mechanical ventilation if needed", "Rehabilitation"],
        "prescription": ["Pain relievers", "Muscle relaxants", "Antibiotics for secondary infections", "No specific antiviral treatment", "Polio vaccine"]
    },
    
    "Polycystic Ovary Syndrome (PCOS)": {
        "description": "A hormonal disorder common among women of reproductive age, characterized by irregular menstrual periods.",
        "symptoms": ["Irregular periods", "Excess hair growth", "Acne", "Weight gain", "Hair loss", "Darkening of skin"],
        "risk_factors": ["Family history", "Insulin resistance", "Inflammation", "Excess androgens", "Obesity"],
        "treatment": ["Birth control pills", "Diabetes medication", "Fertility medications", "Hair removal treatments", "Lifestyle changes"],
        "prescription": ["Metformin", "Birth control pills", "Spironolactone", "Clomiphene", "Letrozole", "Finasteride"]
    },
    
    "Prader-Willi Syndrome": {
        "description": "A rare genetic disorder causing insatiable appetite, leading to chronic overeating and life-threatening obesity.",
        "symptoms": ["Insatiable appetite", "Poor muscle tone", "Short stature", "Cognitive impairment", "Behavioral problems"],
        "risk_factors": ["Genetic deletion or mutation on chromosome 15", "Random genetic error"],
        "treatment": ["Growth hormone therapy", "Dietary management", "Physical therapy", "Behavioral intervention", "Special education"],
        "prescription": ["Growth hormone injections", "Appetite suppressants", "Behavioral medications", "Nutritional supplements"]
    },
    
    "Prostate Cancer": {
        "description": "Cancer that occurs in the prostate, a small walnut-shaped gland in men that produces seminal fluid.",
        "symptoms": ["Difficulty urinating", "Blood in urine or semen", "Bone pain", "Erectile dysfunction", "Decreased force in urine stream"],
        "risk_factors": ["Age", "Race", "Family history", "Obesity", "Geography", "Diet"],
        "treatment": ["Active surveillance", "Surgery", "Radiation therapy", "Hormone therapy", "Chemotherapy", "Immunotherapy"],
        "prescription": ["Leuprolide", "Bicalutamide", "Abiraterone", "Enzalutamide", "Docetaxel", "Sipuleucel-T"]
    },
    
    "Psoriasis": {
        "description": "A skin disease that causes red, itchy scaly patches, most commonly on knees, elbows, trunk and scalp.",
        "symptoms": ["Red patches of skin", "Dry, cracked skin", "Itching and burning", "Thick, ridged nails", "Swollen joints"],
        "risk_factors": ["Family history", "Viral and bacterial infections", "Stress", "Smoking", "Heavy alcohol consumption", "Obesity"],
        "treatment": ["Topical treatments", "Light therapy", "Oral medications", "Injected medications", "Lifestyle changes"],
        "prescription": ["Topical corticosteroids", "Methotrexate", "Adalimumab", "Etanercept", "Ustekinumab", "Secukinumab"]
    },
    
    "Rabies": {
        "description": "A deadly virus spread to people from the saliva of infected animals, transmitted through bites.",
        "symptoms": ["Fever", "Headache", "Nausea", "Vomiting", "Agitation", "Anxiety", "Confusion", "Hyperactivity"],
        "risk_factors": ["Animal bites", "Travel to developing countries", "Activities that may expose to bats", "Occupational exposure"],
        "treatment": ["Post-exposure prophylaxis", "Rabies vaccine", "Rabies immunoglobulin", "Supportive care", "Prevention only"],
        "prescription": ["Rabies vaccine", "Rabies immunoglobulin", "No treatment after symptoms appear - prevention only", "Wound care"]
    },
    
    "Rheumatoid Arthritis": {
        "description": "A chronic inflammatory disorder affecting many joints, including those in hands and feet.",
        "symptoms": ["Tender, warm, swollen joints", "Joint stiffness", "Fatigue", "Fever", "Loss of appetite"],
        "risk_factors": ["Age", "Sex (more common in women)", "Genetics", "Smoking", "Environmental exposures", "Obesity"],
        "treatment": ["DMARDs", "Biologic agents", "Steroids", "Physical therapy", "Surgery", "Lifestyle changes"],
        "prescription": ["Methotrexate", "Hydroxychloroquine", "Adalimumab", "Etanercept", "Prednisone", "Sulfasalazine"]
    },
    
    "Rubella": {
        "description": "A contagious viral infection best known by its distinctive red rash, also called German measles.",
        "symptoms": ["Mild fever", "Headache", "Runny nose", "Red eyes", "Enlarged lymph nodes", "Fine, pink rash"],
        "risk_factors": ["Not being vaccinated", "Travel to areas with outbreaks", "Contact with infected persons", "Pregnancy"],
        "treatment": ["Supportive care", "Rest", "Acetaminophen for fever", "Isolation to prevent spread", "Prenatal care if pregnant"],
        "prescription": ["Acetaminophen", "Rest and fluids", "No specific antiviral treatment", "MMR vaccine for prevention"]
    },
    
    "Schizophrenia": {
        "description": "A serious mental disorder where people interpret reality abnormally, involving hallucinations, delusions and disordered thinking.",
        "symptoms": ["Delusions", "Hallucinations", "Disorganized speech", "Abnormal motor behavior", "Negative symptoms"],
        "risk_factors": ["Genetics", "Brain chemistry", "Environment", "Drug use", "Stress", "Prenatal factors"],
        "treatment": ["Antipsychotic medications", "Psychosocial interventions", "Coordinated specialty care", "Hospitalization", "Rehabilitation"],
        "prescription": ["Risperidone", "Olanzapine", "Quetiapine", "Aripiprazole", "Haloperidol", "Clozapine"]
    },
    
    "Scoliosis": {
        "description": "A sideways curvature of the spine that occurs most often during growth spurts before puberty.",
        "symptoms": ["Uneven shoulders", "Prominent ribs", "Uneven waist", "Leaning to one side", "Back pain"],
        "risk_factors": ["Age", "Sex (more common in girls)", "Family history", "Genetics", "Neuromuscular conditions"],
        "treatment": ["Observation", "Bracing", "Surgery", "Physical therapy", "Pain management"],
        "prescription": ["Pain medications if needed", "No specific medications - mainly mechanical treatment", "Muscle relaxants"]
    },
    
    "Sepsis": {
        "description": "A potentially life-threatening condition caused by the body's response to an infection.",
        "symptoms": ["High heart rate", "Fever or low body temperature", "Shivering", "Confusion", "Extreme pain", "Shortness of breath"],
        "risk_factors": ["Age", "Compromised immune system", "Chronic illnesses", "Recent surgery", "Invasive devices"],
        "treatment": ["Antibiotics", "IV fluids", "Vasopressors", "Supportive care", "Surgery if needed", "Source control"],
        "prescription": ["Broad-spectrum antibiotics", "Norepinephrine", "Vasopressin", "Corticosteroids", "IV fluids"]
    },
    
    "Sickle Cell Anemia": {
        "description": "An inherited red blood cell disorder where there aren't enough healthy red blood cells to carry oxygen throughout the body.",
        "symptoms": ["Anemia", "Episodes of pain", "Swelling", "Frequent infections", "Delayed growth", "Vision problems"],
        "risk_factors": ["Genetic inheritance", "African, Hispanic, Middle Eastern, Asian, or Mediterranean ancestry"],
        "treatment": ["Pain management", "Blood transfusions", "Medications", "Bone marrow transplant", "Gene therapy"],
        "prescription": ["Hydroxyurea", "Voxelotor", "Crizanlizumab", "Pain medications", "Folic acid supplements", "L-glutamine"]
    },
    
    "Sinusitis": {
        "description": "Inflammation or swelling of the tissue lining the sinuses, often caused by infection.",
        "symptoms": ["Nasal congestion", "Thick nasal discharge", "Postnasal drip", "Pain around eyes", "Reduced sense of smell"],
        "risk_factors": ["Upper respiratory tract infections", "Allergies", "Nasal polyps", "Deviated nasal septum", "Immune deficiencies"],
        "treatment": ["Saline nasal irrigation", "Nasal corticosteroids", "Decongestants", "Antibiotics if bacterial", "Surgery"],
        "prescription": ["Fluticasone nasal spray", "Pseudoephedrine", "Amoxicillin", "Azithromycin", "Mucolytics"]
    },
    
    "Sleep Apnea": {
        "description": "A potentially serious sleep disorder where breathing repeatedly stops and starts during sleep.",
        "symptoms": ["Loud snoring", "Gasping for air during sleep", "Morning headache", "Difficulty staying asleep", "Excessive daytime sleepiness"],
        "risk_factors": ["Excess weight", "Neck circumference", "Narrowed airway", "Being male", "Age", "Family history"],
        "treatment": ["Continuous positive airway pressure (CPAP)", "Oral appliances", "Surgery", "Lifestyle changes", "Weight loss"],
        "prescription": ["No specific medications", "CPAP therapy", "Modafinil for daytime sleepiness", "Oral appliances"]
    },
    
    "Spina Bifida": {
        "description": "A birth defect that occurs when the spine and spinal cord don't form properly during fetal development.",
        "symptoms": ["Visible opening in spine", "Partial or complete paralysis", "Bowel and bladder problems", "Orthopedic problems"],
        "risk_factors": ["Folic acid deficiency", "Family history", "Certain medications", "Diabetes", "Obesity"],
        "treatment": ["Surgery", "Physical therapy", "Assistive devices", "Bowel and bladder management", "Orthopedic care"],
        "prescription": ["Folic acid supplements during pregnancy for prevention", "Medications for associated conditions", "Antibiotics"]
    },
    
    "Stroke": {
        "description": "A medical emergency that occurs when blood supply to part of brain is interrupted or reduced.",
        "symptoms": ["Sudden numbness", "Confusion", "Trouble speaking", "Vision problems", "Severe headache", "Trouble walking"],
        "risk_factors": ["High blood pressure", "Smoking", "Diabetes", "High cholesterol", "Age", "Atrial fibrillation"],
        "treatment": ["Clot-busting medications", "Emergency procedures", "Medications", "Rehabilitation", "Surgery"],
        "prescription": ["Aspirin", "Warfarin", "Atorvastatin", "Lisinopril", "Tissue plasminogen activator (tPA)", "Clopidogrel"]
    },
    
    "Systemic Lupus Erythematosus (SLE)": {
        "description": "A systemic autoimmune disease where the body's immune system attacks its own tissues and organs.",
        "symptoms": ["Fatigue", "Joint pain", "Skin rash", "Fever", "Weight loss", "Hair loss", "Mouth ulcers"],
        "risk_factors": ["Sex (more common in women)", "Age", "Race", "Family history", "Environmental triggers"],
        "treatment": ["NSAIDs", "Antimalarial drugs", "Corticosteroids", "Immunosuppressants", "Biological therapies", "Lifestyle changes"],
        "prescription": ["Hydroxychloroquine", "Prednisone", "Methotrexate", "Belimumab", "Rituximab", "Cyclophosphamide"]
    },
    
    "Testicular Cancer": {
        "description": "Cancer that occurs in the testicles, most common in American males aged 15 to 35.",
        "symptoms": ["A lump in either testicle", "Feeling of heaviness", "Dull ache in abdomen", "Sudden fluid collection", "Pain or discomfort"],
        "risk_factors": ["Undescended testicle", "Family history", "HIV infection", "Age", "Race", "Previous testicular cancer"],
        "treatment": ["Surgery", "Chemotherapy", "Radiation therapy", "Active surveillance", "High-dose chemotherapy"],
        "prescription": ["Cisplatin", "Etoposide", "Bleomycin", "Carboplatin", "Ifosfamide", "Paclitaxel"]
    },
    
    "Tetanus": {
        "description": "A serious bacterial infection affecting the nervous system and causing muscles throughout the body to tighten.",
        "symptoms": ["Jaw cramping", "Sudden muscle spasms", "Stiff neck muscles", "Difficulty swallowing", "High fever"],
        "risk_factors": ["Lack of vaccination", "Cuts or wounds", "Burns", "Animal bites", "Contaminated objects", "IV drug use"],
        "treatment": ["Wound care", "Medications", "Supportive care", "Vaccination", "Antitoxin"],
        "prescription": ["Tetanus immunoglobulin", "Antibiotics (penicillin)", "Muscle relaxants", "Sedatives", "Tetanus vaccine"]
    },
    
    "Thyroid Cancer": {
        "description": "Cancer that begins in the thyroid gland, located at the base of the neck below Adam's apple.",
        "symptoms": ["A lump in the neck", "Changes to voice", "Difficulty swallowing", "Pain in neck", "Swollen lymph nodes"],
        "risk_factors": ["Female gender", "Exposure to radiation", "Certain inherited syndromes", "Iodine in diet", "Age"],
        "treatment": ["Surgery", "Radioactive iodine", "Thyroid hormone therapy", "External radiation", "Chemotherapy"],
        "prescription": ["Levothyroxine", "Radioactive iodine", "Vandetanib", "Cabozantinib", "Sorafenib", "Lenvatinib"]
    },
    
    "Tonsillitis": {
        "description": "Inflammation of the tonsils, two oval-shaped pads of tissue at the back of the throat.",
        "symptoms": ["Red, swollen tonsils", "White or yellow coating", "Sore throat", "Difficult swallowing", "Fever"],
        "risk_factors": ["Young age", "Frequent exposure to germs", "Compromised immune system", "School or daycare attendance"],
        "treatment": ["Supportive care", "Antibiotics if bacterial", "Pain relievers", "Surgery if recurrent", "Throat gargles"],
        "prescription": ["Penicillin", "Azithromycin", "Cephalexin", "Pain relievers", "Throat lozenges", "Amoxicillin"]
    },
    
    "Tourette Syndrome": {
        "description": "A neurological disorder involving repetitive, stereotyped, involuntary movements and vocalizations called tics.",
        "symptoms": ["Motor tics", "Vocal tics", "Multiple tics", "Tics that change over time", "Tics preceded by urge"],
        "risk_factors": ["Genetics", "Male gender", "Premature birth", "Low birth weight", "Maternal stress", "Infections"],
        "treatment": ["Medications", "Behavioral therapy", "Deep brain stimulation", "Supportive therapy", "Education"],
        "prescription": ["Haloperidol", "Pimozide", "Fluphenazine", "Risperidone", "Aripiprazole", "Topiramate"]
    },
    
    "Tuberculosis": {
        "description": "A potentially serious infectious disease that mainly affects the lungs, caused by bacteria.",
        "symptoms": ["Cough lasting 3+ weeks", "Coughing up blood", "Chest pain", "Weakness", "Weight loss", "Fever", "Night sweats"],
        "risk_factors": ["Weakened immune system", "Travel to certain countries", "Living in crowded conditions", "Healthcare work", "Substance abuse"],
        "treatment": ["Antibiotics", "Directly observed therapy", "Treatment for drug-resistant TB", "Isolation", "Contact tracing"],
        "prescription": ["Isoniazid", "Rifampin", "Ethambutol", "Pyrazinamide", "Streptomycin", "Fluoroquinolones"]
    },
    
    "Turner Syndrome": {
        "description": "A genetic condition affecting females where one X chromosome is missing or partially missing.",
        "symptoms": ["Short stature", "Swelling", "Broad chest", "Low hairline", "Heart defects", "Kidney problems"],
        "risk_factors": ["Random genetic error", "Not inherited from parents", "Maternal age"],
        "treatment": ["Growth hormone therapy", "Estrogen therapy", "Regular monitoring", "Treatment of associated conditions", "Fertility treatments"],
        "prescription": ["Growth hormone injections", "Estrogen replacement therapy", "Medications for associated conditions", "Calcium supplements"]
    },
    
    "Typhoid Fever": {
        "description": "A bacterial infection due to Salmonella typhi that can spread throughout the body.",
        "symptoms": ["High fever", "Headache", "Stomach pain", "Weakness", "Vomiting", "Diarrhea or constipation"],
        "risk_factors": ["Travel to areas with poor sanitation", "Contact with infected person", "Contaminated food or water", "Age"],
        "treatment": ["Antibiotics", "Supportive care", "Fluid replacement", "Prevention through vaccination", "Isolation"],
        "prescription": ["Ciprofloxacin", "Azithromycin", "Ceftriaxone", "Chloramphenicol", "Oral rehydration", "Typhoid vaccine"]
    },
    
    "Ulcerative Colitis": {
        "description": "A chronic disease causing inflammation and ulcers in the digestive tract, affecting the colon and rectum.",
        "symptoms": ["Diarrhea with blood", "Abdominal pain", "Rectal bleeding", "Weight loss", "Fatigue", "Fever"],
        "risk_factors": ["Age", "Race", "Family history", "Immune system malfunction", "Environmental factors"],
        "treatment": ["Anti-inflammatory drugs", "Immune suppressants", "Other medications", "Surgery", "Dietary changes"],
        "prescription": ["Sulfasalazine", "Mesalamine", "Prednisone", "Azathioprine", "Infliximab", "Adalimumab"]
    },
    
    "Urinary Tract Infection": {
        "description": "An infection in any part of the urinary system — kidneys, ureters, bladder and urethra.",
        "symptoms": ["Strong urge to urinate", "Burning sensation", "Frequent urination", "Cloudy urine", "Pelvic pain"],
        "risk_factors": ["Female anatomy", "Sexual activity", "Certain contraceptives", "Menopause", "Kidney stones", "Catheter use"],
        "treatment": ["Antibiotics", "Pain medication", "Increased fluid intake", "Prevention measures", "Cranberry products"],
        "prescription": ["Trimethoprim-sulfamethoxazole", "Nitrofurantoin", "Ciprofloxacin", "Fosfomycin", "Cephalexin", "Phenazopyridine"]
    },
    
    "Urinary Tract Infection (UTI)": {
        "description": "An infection in any part of the urinary system — kidneys, ureters, bladder and urethra.",
        "symptoms": ["Strong urge to urinate", "Burning sensation", "Frequent urination", "Cloudy urine", "Pelvic pain"],
        "risk_factors": ["Female anatomy", "Sexual activity", "Certain contraceptives", "Menopause", "Kidney stones", "Catheter use"],
        "treatment": ["Antibiotics", "Pain medication", "Increased fluid intake", "Prevention measures", "Cranberry products"],
        "prescription": ["Trimethoprim-sulfamethoxazole", "Nitrofurantoin", "Ciprofloxacin", "Fosfomycin", "Cephalexin", "Phenazopyridine"]
    },
    
    "Williams Syndrome": {
        "description": "A genetic condition characterized by medical problems including cardiovascular disease and developmental delays.",
        "symptoms": ["Distinctive facial features", "Heart problems", "Developmental delays", "Learning difficulties", "Personality traits"],
        "risk_factors": ["Random genetic deletion", "Not typically inherited", "Advanced paternal age"],
        "treatment": ["Regular monitoring", "Treatment of heart problems", "Educational support", "Therapies", "Calcium management"],
        "prescription": ["Medications for heart conditions", "Calcium supplements", "Treatment for associated conditions", "Blood pressure medications"]
    },
    
    "Zika Virus": {
        "description": "A mosquito-borne viral infection that can cause serious birth defects if contracted during pregnancy.",
        "symptoms": ["Fever", "Rash", "Headache", "Joint pain", "Conjunctivitis", "Muscle pain"],
        "risk_factors": ["Mosquito bites", "Sexual transmission", "Mother-to-child transmission", "Blood transfusion", "Travel to endemic areas"],
        "treatment": ["Supportive care", "Rest", "Fluids", "Pain relief", "No specific treatment", "Prevention measures"],
        "prescription": ["Acetaminophen", "Avoid aspirin", "Rest and fluids", "No specific antiviral treatment", "Contraception counseling"]
    }
}

def get_disease_info(disease_name):
    """
    Get comprehensive information about a specific disease
    """
    return DISEASE_DATABASE.get(disease_name, None)

def get_available_diseases():
    """
    Get list of all diseases with available information
    """
    return list(DISEASE_DATABASE.keys())

def display_disease_info(disease_name):
    """
    Display formatted disease information with dosage for prescriptions
    """
    info = get_disease_info(disease_name)
    if not info:
        print(f"\n❌ No information available for '{disease_name}'")
        return
    
    print(f"\n{'='*70}")
    print(f"🏥 COMPREHENSIVE DISEASE INFORMATION: {disease_name.upper()}")
    print(f"{'='*70}")
    
    print(f"\n📖 DESCRIPTION:")
    print(f"   {info['description']}")
    
    print(f"\n🔍 COMMON SYMPTOMS:")
    for symptom in info['symptoms']:
        print(f"   • {symptom}")
    
    print(f"\n⚠️  RISK FACTORS:")
    for risk_factor in info['risk_factors']:
        print(f"   • {risk_factor}")
    
    print(f"\n💊 TREATMENT OPTIONS:")
    for treatment in info['treatment']:
        print(f"   • {treatment}")
    
    print(f"\n💉 COMMON PRESCRIPTIONS (with dosage):")
    for medication in info['prescription']:
        dosage = get_medication_dosage(medication)
        print(f"   • {medication} — {dosage}")
    
    print(f"\n{'='*70}")
    print(f"⚠️  IMPORTANT MEDICAL DISCLAIMER:")
    print(f"This information is for educational purposes only and should not")
    print(f"replace professional medical advice, diagnosis, or treatment.")
    print(f"Always consult qualified healthcare professionals for:")
    print(f"• Proper diagnosis and treatment recommendations")
    print(f"• Medication dosing and interactions")
    print(f"• Management of serious or chronic conditions")
    print(f"{'='*70}")

def search_diseases_by_symptom(symptom):
    """
    Find diseases that commonly present with a specific symptom
    """
    matching_diseases = []
    symptom_lower = symptom.lower()
    
    for disease, info in DISEASE_DATABASE.items():
        for disease_symptom in info['symptoms']:
            if symptom_lower in disease_symptom.lower():
                matching_diseases.append(disease)
                break
    
    return matching_diseases

def get_diseases_by_category():
    """
    Organize diseases by medical categories for better navigation
    """
    categories = {
        'Infectious Diseases': ['Influenza', 'Common Cold', 'Pneumonia', 'Tuberculosis', 'Malaria', 'Dengue Fever', 
                               'Hepatitis', 'Hepatitis B', 'HIV/AIDS', 'Chickenpox', 'Measles', 'Mumps', 'Rubella', 'Zika Virus',
                               'Ebola Virus', 'Cholera', 'Typhoid Fever', 'Lyme Disease', 'Pneumocystis Pneumonia (PCP)',
                               'Rabies', 'Tetanus', 'Polio'],
        
        'Respiratory Conditions': ['Asthma', 'Bronchitis', 'Chronic Obstructive Pulmonary Disease (COPD)', 'Pneumonia', 
                                  'Sleep Apnea', 'Pneumothorax', 'Cystic Fibrosis', 'Sinusitis'],
        
        'Cardiovascular Diseases': ['Hypertension', 'Coronary Artery Disease', 'Myocardial Infarction (Heart Attack)',
                                   'Stroke', 'Atherosclerosis', 'Hypertensive Heart Disease'],
        
        'Mental Health Disorders': ['Depression', 'Anxiety Disorders', 'Bipolar Disorder', 'Schizophrenia', 
                                   'Obsessive-Compulsive Disorder (OCD)', 'Eating Disorders (Anorexia, Bulimia)'],
        
        'Cancer Types': ['Lung Cancer', 'Breast Cancer', 'Prostate Cancer', 'Colorectal Cancer', 'Liver Cancer',
                        'Kidney Cancer', 'Pancreatic Cancer', 'Thyroid Cancer', 'Bladder Cancer', 'Brain Tumor',
                        'Ovarian Cancer', 'Testicular Cancer', 'Melanoma', 'Lymphoma', 'Esophageal Cancer'],
        
        'Autoimmune Diseases': ['Rheumatoid Arthritis', 'Systemic Lupus Erythematosus (SLE)', 'Multiple Sclerosis',
                               'Crohn\'s Disease', 'Ulcerative Colitis', 'Psoriasis'],
        
        'Neurological Disorders': ['Alzheimer\'s Disease', 'Parkinson\'s Disease', 'Epilepsy', 'Migraine', 
                                  'Multiple Sclerosis', 'Dementia', 'Stroke', 'Tourette Syndrome'],
        
        'Genetic/Congenital Conditions': ['Down Syndrome', 'Sickle Cell Anemia', 'Cystic Fibrosis', 'Hemophilia',
                                         'Muscular Dystrophy', 'Turner Syndrome', 'Klinefelter Syndrome',
                                         'Williams Syndrome', 'Prader-Willi Syndrome', 'Marfan Syndrome',
                                         'Spina Bifida', 'Cerebral Palsy', 'Autism Spectrum Disorder (ASD)'],
        
        'Endocrine/Metabolic Disorders': ['Diabetes', 'Hypothyroidism', 'Hyperthyroidism', 'Hyperglycemia', 'Hypoglycemia',
                                         'Polycystic Ovary Syndrome (PCOS)'],
                                         
        'Gastrointestinal Disorders': ['Gastroenteritis', 'Crohn\'s Disease', 'Ulcerative Colitis', 'Diverticulitis',
                                      'Cholecystitis', 'Pancreatitis', 'Cirrhosis', 'Liver Disease', 'Hemorrhoids'],
        
        'Musculoskeletal Disorders': ['Osteoarthritis', 'Rheumatoid Arthritis', 'Osteoporosis', 'Fibromyalgia',
                                     'Gout', 'Muscular Dystrophy', 'Scoliosis', 'Osteomyelitis'],
        
        'Dermatological Conditions': ['Eczema', 'Psoriasis', 'Acne', 'Melanoma'],
        
        'Genitourinary Disorders': ['Urinary Tract Infection', 'Urinary Tract Infection (UTI)', 'Chronic Kidney Disease',
                                   'Kidney Disease', 'Kidney Cancer', 'Endometriosis'],
        
        'Eye and ENT Disorders': ['Cataracts', 'Glaucoma', 'Conjunctivitis (Pink Eye)', 'Otitis Media (Ear Infection)',
                                 'Sinusitis', 'Tonsillitis']
    }
    
    return categories

if __name__ == "__main__":
    # Test the module
    print("📚 Comprehensive Disease Knowledge Database loaded successfully!")
    print(f"📊 Total diseases: {len(DISEASE_DATABASE)}")
    print(f"💊 Total medications with dosage info: {len(MEDICATION_DOSAGE)}")
    
    # Display categories
    categories = get_diseases_by_category()
    print(f"\n📋 Disease categories available:")
    for category, diseases in categories.items():
        print(f"   • {category}: {len(diseases)} diseases")
    
    # Test a specific disease
    test_disease = "Diabetes"
    print(f"\n🧪 Testing with sample disease: {test_disease}")
    if test_disease in DISEASE_DATABASE:
        display_disease_info(test_disease)