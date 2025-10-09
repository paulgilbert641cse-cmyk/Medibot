# disease_descriptions.py

disease_info = {
    "Influenza": {"group": "Respiratory", "description": "Influenza is a viral infection that attacks the respiratory system.", "treatment": "Rest, fluids, and antiviral medications if prescribed."},
    "Common Cold": {"group": "Respiratory", "description": "A viral infection causing sneezing, runny nose, and mild fever.", "treatment": "Rest, hydration, and over-the-counter cold medications."},
    "Eczema": {"group": "Other", "description": "A condition causing itchy, inflamed skin.", "treatment": "Moisturizers, anti-inflammatory creams, and avoiding triggers."},
    "Asthma": {"group": "Respiratory", "description": "Airways narrow and swell, causing difficulty breathing.", "treatment": "Inhalers, avoiding triggers, and medications as prescribed."},
    "Hyperthyroidism": {"group": "Metabolic", "description": "Overactive thyroid producing excess hormones.", "treatment": "Medications, radioactive iodine therapy, or surgery."},
    "Allergic Rhinitis": {"group": "Other", "description": "Allergic reaction causing sneezing, runny nose, and congestion.", "treatment": "Antihistamines, nasal sprays, and avoiding allergens."},
    "Anxiety Disorders": {"group": "Neurological", "description": "Mental health disorders causing excessive anxiety and worry.", "treatment": "Therapy, counseling, and medications if needed."},
    "Diabetes": {"group": "Metabolic", "description": "Chronic condition affecting blood sugar regulation.", "treatment": "Diet, exercise, and insulin or oral medications."},
    "Gastroenteritis": {"group": "Other", "description": "Inflammation of the stomach and intestines causing vomiting and diarrhea.", "treatment": "Hydration, rest, and medications if severe."},
    "Pancreatitis": {"group": "Metabolic", "description": "Inflammation of the pancreas causing abdominal pain.", "treatment": "Hospitalization, pain management, and dietary changes."},
    "Rheumatoid Arthritis": {"group": "Other", "description": "Autoimmune disorder affecting joints.", "treatment": "Anti-inflammatory medications, physical therapy, and lifestyle changes."},
    "Depression": {"group": "Neurological", "description": "Mental health disorder causing persistent sadness and lack of interest.", "treatment": "Therapy, counseling, and antidepressant medications."},
    "Liver Cancer": {"group": "Other", "description": "Malignant tumor in the liver.", "treatment": "Surgery, chemotherapy, and targeted therapies."},
    "Stroke": {"group": "Neurological", "description": "Interruption of blood flow to the brain causing tissue damage.", "treatment": "Emergency care, medications, and rehabilitation."},
    "Urinary Tract Infection": {"group": "Other", "description": "Infection in the urinary system causing pain and frequent urination.", "treatment": "Antibiotics and hydration."},
    "Dengue Fever": {"group": "Other", "description": "Viral infection spread by mosquitoes causing fever and body pain.", "treatment": "Rest, fluids, and medical supervision for severe cases."},
    "Hepatitis": {"group": "Other", "description": "Inflammation of the liver caused by viruses or toxins.", "treatment": "Antiviral medications, lifestyle changes, and monitoring."},
    "Kidney Cancer": {"group": "Other", "description": "Cancer affecting the kidneys.", "treatment": "Surgery, chemotherapy, and targeted therapy."},
    "Migraine": {"group": "Neurological", "description": "Severe headaches often accompanied by nausea and sensitivity to light.", "treatment": "Pain relievers, preventive medications, and lifestyle adjustments."},
    "Muscular Dystrophy": {"group": "Other", "description": "Group of genetic disorders causing muscle weakness.", "treatment": "Physical therapy, medications, and supportive care."},
    "Sinusitis": {"group": "Respiratory", "description": "Inflammation of the sinuses causing congestion and pain.", "treatment": "Decongestants, nasal sprays, and antibiotics if bacterial."},
    "Ulcerative Colitis": {"group": "Other", "description": "Chronic inflammation of the colon and rectum.", "treatment": "Anti-inflammatory medications and dietary management."},
    "Bipolar Disorder": {"group": "Neurological", "description": "Mental disorder causing extreme mood swings.", "treatment": "Mood stabilizers, therapy, and lifestyle management."},
    "Bronchitis": {"group": "Respiratory", "description": "Inflammation of the bronchial tubes causing cough.", "treatment": "Rest, fluids, and medications as prescribed."},
    "Cerebral Palsy": {"group": "Neurological", "description": "Group of disorders affecting movement and posture.", "treatment": "Physical therapy, medications, and supportive care."},
    "Colorectal Cancer": {"group": "Other", "description": "Cancer of the colon or rectum.", "treatment": "Surgery, chemotherapy, and targeted therapy."},
    "Kidney Disease": {"group": "Other", "description": "Chronic condition affecting kidney function.", "treatment": "Medication, dialysis, and lifestyle management."},
    "Liver Disease": {"group": "Other", "description": "Disorder affecting liver function.", "treatment": "Medication, lifestyle changes, and monitoring."},
    "Malaria": {"group": "Other", "description": "Mosquito-borne infectious disease causing fever and chills.", "treatment": "Antimalarial medications and hydration."},
    "Osteoporosis": {"group": "Other", "description": "Weakening of bones leading to higher fracture risk.", "treatment": "Calcium, vitamin D, exercise, and medications."},
    "Pneumonia": {"group": "Respiratory", "description": "Infection that inflames air sacs in the lungs.", "treatment": "Antibiotics, rest, and fluids."},
    "Psoriasis": {"group": "Other", "description": "Skin condition causing red, scaly patches.", "treatment": "Topical treatments, light therapy, and medications."},
    "Rubella": {"group": "Other", "description": "Viral infection causing rash and fever.", "treatment": "Rest, fluids, and supportive care."},
    "Tuberculosis": {"group": "Respiratory", "description": "Bacterial infection affecting lungs.", "treatment": "Long-term antibiotics as prescribed."},
    "Alzheimer's Disease": {"group": "Neurological", "description": "Progressive brain disorder causing memory loss.", "treatment": "Medications and cognitive therapy."},
    "Parkinson's Disease": {"group": "Neurological", "description": "Progressive nervous system disorder affecting movement.", "treatment": "Medications and physical therapy."}
    

    
}
diseases.update({
    "Allergic Rhinitis": {
        "group": "Other",
        "description": "Allergic reaction causing sneezing, congestion, and itchy eyes.",
        "treatment": "Antihistamines, nasal sprays, and avoiding allergens."
    },
    "Cirrhosis": {
        "group": "Other",
        "description": "Chronic liver damage causing fatigue, jaundice, and fluid accumulation.",
        "treatment": "Medication, lifestyle changes, and sometimes liver transplant."
    },
    "Conjunctivitis (Pink Eye)": {
        "group": "Other",
        "description": "Inflammation of the conjunctiva causing red, itchy, watery eyes.",
        "treatment": "Antibiotic drops if bacterial, hygiene, and artificial tears."
    },
    "Kidney Disease": {
        "group": "Other",
        "description": "Chronic loss of kidney function affecting waste removal.",
        "treatment": "Diet, medications, dialysis, or transplant."
    },
    "Liver Disease": {
        "group": "Other",
        "description": "Diseases affecting liver function, causing fatigue and jaundice.",
        "treatment": "Medication, lifestyle changes, and monitoring."
    },
    "Malaria": {
        "group": "Other",
        "description": "Mosquito-borne infection causing fever, chills, and fatigue.",
        "treatment": "Antimalarial medications and supportive care."
    },
    "Osteoporosis": {
        "group": "Other",
        "description": "Weakening of bones increasing fracture risk.",
        "treatment": "Calcium/vitamin D, exercise, and medications."
    },
    "Pneumothorax": {
        "group": "Respiratory",
        "description": "Collapsed lung causing sudden chest pain and shortness of breath.",
        "treatment": "Observation, needle aspiration, or chest tube insertion."
    },
    "Polio": {
        "group": "Neurological",
        "description": "Viral infection causing paralysis and muscle weakness.",
        "treatment": "Supportive care and rehabilitation; prevention via vaccine."
    },
    "Prader-Willi Syndrome": {
        "group": "Other",
        "description": "Genetic disorder causing insatiable appetite and low muscle tone.",
        "treatment": "Diet control, growth hormone therapy, and behavioral support."
    },
    "Psoriasis": {
        "group": "Other",
        "description": "Chronic skin condition causing red, scaly patches.",
        "treatment": "Topical treatments, phototherapy, and systemic medications."
    },
    "Rabies": {
        "group": "Other",
        "description": "Viral infection transmitted via animal bites affecting the nervous system.",
        "treatment": "Post-exposure vaccination immediately after exposure."
    },
    "Rubella": {
        "group": "Other",
        "description": "Viral infection causing rash and fever, dangerous during pregnancy.",
        "treatment": "Supportive care; prevention via vaccine."
    },
    "Sepsis": {
        "group": "Other",
        "description": "Life-threatening body response to infection causing organ failure.",
        "treatment": "Hospital care with antibiotics and supportive treatment."
    },
    "Sleep Apnea": {
        "group": "Other",
        "description": "Disorder causing interrupted breathing during sleep.",
        "treatment": "CPAP devices, weight management, and lifestyle changes."
    },
    "Tuberculosis": {
        "group": "Respiratory",
        "description": "Bacterial infection affecting lungs causing cough and fever.",
        "treatment": "Long-term antibiotics and monitoring."
    },
    "Typhoid Fever": {
        "group": "Other",
        "description": "Bacterial infection causing fever, fatigue, and abdominal pain.",
        "treatment": "Antibiotics and hydration."
    },
    "Zika Virus": {
        "group": "Other",
        "description": "Mosquito-borne viral infection causing fever, rash, and joint pain.",
        "treatment": "Supportive care and hydration."
    },
    "Acne": {
        "group": "Other",
        "description": "Skin condition causing pimples and inflammation.",
        "treatment": "Topical treatments, antibiotics, and skincare."
    },
    "Alzheimer's Disease": {
        "group": "Neurological",
        "description": "Progressive brain disorder causing memory loss and confusion.",
        "treatment": "Medications, cognitive therapy, and supportive care."
    },
    "Anemia": {
        "group": "Other",
        "description": "Low red blood cell count causing fatigue and weakness.",
        "treatment": "Iron supplements, diet, and treatment of underlying cause."
    },
    "Appendicitis": {
        "group": "Other",
        "description": "Inflammation of the appendix causing abdominal pain.",
        "treatment": "Surgical removal (appendectomy)."
    },
    "Autism Spectrum Disorder (ASD)": {
        "group": "Neurological",
        "description": "Developmental disorder affecting social interactions and behavior.",
        "treatment": "Behavioral therapy, educational support, and medications if needed."
    },
    "Breast Cancer": {
        "group": "Other",
        "description": "Malignant tumor in breast tissue causing lumps and fatigue.",
        "treatment": "Surgery, chemotherapy, radiation, and targeted therapy."
    },
    "Cholera": {
        "group": "Other",
        "description": "Bacterial infection causing severe diarrhea and dehydration.",
        "treatment": "Hydration, oral rehydration salts, and antibiotics."
    },
    "Cholecystitis": {
        "group": "Other",
        "description": "Inflammation of the gallbladder causing abdominal pain.",
        "treatment": "Antibiotics, pain management, and sometimes surgery."
    },
    "Chickenpox": {
        "group": "Other",
        "description": "Viral infection causing itchy red rash and fever.",
        "treatment": "Supportive care; prevention via vaccination."
    },
    "Cataracts": {
        "group": "Other",
        "description": "Clouding of the eye lens causing blurred vision.",
        "treatment": "Surgical removal of cataract."
    },
    "Chronic Kidney Disease": {
        "group": "Other",
        "description": "Gradual loss of kidney function affecting waste removal.",
        "treatment": "Medications, dialysis, and diet management."
    }
})
diseases.update({
    "Chronic Obstructive Pulmonary Disease (COPD)": {
        "group": "Respiratory",
        "description": "Progressive lung disease causing breathing difficulty and coughing.",
        "treatment": "Bronchodilators, steroids, oxygen therapy, and pulmonary rehabilitation."
    },
    "Colorectal Cancer": {
        "group": "Other",
        "description": "Cancer of the colon or rectum causing changes in bowel habits and weight loss.",
        "treatment": "Surgery, chemotherapy, and radiation therapy."
    },
    "Conjunctivitis (Pink Eye)": {
        "group": "Other",
        "description": "Inflammation of the eye's conjunctiva causing redness and irritation.",
        "treatment": "Antibiotics if bacterial, eye drops, and good hygiene practices."
    },
    "Coronary Artery Disease": {
        "group": "Cardiovascular",
        "description": "Narrowing of heart arteries leading to chest pain and heart attacks.",
        "treatment": "Medications, lifestyle changes, angioplasty, or bypass surgery."
    },
    "Crohn's Disease": {
        "group": "Other",
        "description": "Chronic inflammation of the gastrointestinal tract causing pain and diarrhea.",
        "treatment": "Anti-inflammatory drugs, immune suppressants, and sometimes surgery."
    },
    "Cystic Fibrosis": {
        "group": "Respiratory",
        "description": "Genetic disorder affecting lungs and digestive system with thick mucus production.",
        "treatment": "Chest physiotherapy, medications, and nutritional support."
    },
    "Dementia": {
        "group": "Neurological",
        "description": "Cognitive decline affecting memory, thinking, and behavior.",
        "treatment": "Medications, cognitive therapies, and supportive care."
    },
    "Depression": {
        "group": "Other",
        "description": "Mental health disorder causing persistent sadness and lack of energy.",
        "treatment": "Therapy, antidepressants, and lifestyle changes."
    },
    "Diabetes": {
        "group": "Metabolic",
        "description": "Disorder affecting blood sugar levels causing fatigue and thirst.",
        "treatment": "Insulin therapy, diet management, and exercise."
    },
    "Diverticulitis": {
        "group": "Other",
        "description": "Inflammation of small pouches in the colon causing abdominal pain and fever.",
        "treatment": "Antibiotics, dietary changes, and sometimes surgery."
    },
    "Down Syndrome": {
        "group": "Neurological",
        "description": "Genetic condition causing developmental delays and intellectual disability.",
        "treatment": "Supportive care, therapy, and educational programs."
    },
    "Eating Disorders (Anorexia, Bulimia, etc.)": {
        "group": "Other",
        "description": "Mental health conditions affecting eating habits and body image.",
        "treatment": "Therapy, nutritional counseling, and medical support."
    },
    "Ebola Virus": {
        "group": "Other",
        "description": "Severe viral infection causing fever, hemorrhaging, and multi-organ failure.",
        "treatment": "Supportive care and experimental treatments."
    },
    "Eczema": {
        "group": "Other",
        "description": "Chronic skin condition causing itching, redness, and inflammation.",
        "treatment": "Moisturizers, corticosteroids, and avoiding triggers."
    },
    "Endometriosis": {
        "group": "Other",
        "description": "Condition where tissue similar to the uterus lining grows outside the uterus causing pain.",
        "treatment": "Pain management, hormone therapy, and surgery."
    },
    "Esophageal Cancer": {
        "group": "Other",
        "description": "Cancer affecting the esophagus causing difficulty swallowing and weight loss.",
        "treatment": "Surgery, chemotherapy, and radiation therapy."
    },
    "Epilepsy": {
        "group": "Neurological",
        "description": "Neurological disorder causing recurrent seizures.",
        "treatment": "Antiepileptic drugs and sometimes surgery."
    },
    "Fibromyalgia": {
        "group": "Other",
        "description": "Disorder causing widespread muscle pain, fatigue, and sleep disturbances.",
        "treatment": "Pain management, therapy, and lifestyle adjustments."
    },
    "Gastroenteritis": {
        "group": "Other",
        "description": "Inflammation of the stomach and intestines causing diarrhea and vomiting.",
        "treatment": "Hydration, rest, and sometimes medications."
    },
    "Glaucoma": {
        "group": "Other",
        "description": "Eye condition that damages the optic nerve causing vision loss.",
        "treatment": "Eye drops, medications, or surgery."
    },
    "Gout": {
        "group": "Other",
        "description": "Form of arthritis causing severe joint pain due to uric acid buildup.",
        "treatment": "Anti-inflammatory drugs and dietary changes."
    },
    "Hemophilia": {
        "group": "Other",
        "description": "Genetic disorder impairing blood clotting leading to excessive bleeding.",
        "treatment": "Clotting factor replacement and preventive care."
    },
    "Hemorrhoids": {
        "group": "Other",
        "description": "Swollen veins in the rectum or anus causing pain and bleeding.",
        "treatment": "Topical treatments, fiber-rich diet, and sometimes surgery."
    },
    "Hepatitis": {
        "group": "Other",
        "description": "Inflammation of the liver often caused by viral infection.",
        "treatment": "Antiviral drugs and supportive care."
    },
    "Hepatitis B": {
        "group": "Other",
        "description": "Viral infection causing liver inflammation and damage.",
        "treatment": "Antiviral therapy and vaccination."
    },
    "Hyperglycemia": {
        "group": "Metabolic",
        "description": "High blood sugar levels causing thirst and fatigue.",
        "treatment": "Medication, diet control, and monitoring glucose levels."
    },
    "Hyperthyroidism": {
        "group": "Other",
        "description": "Overactive thyroid gland causing rapid heartbeat and weight loss.",
        "treatment": "Medication, radioactive iodine, or surgery."
    },
    "Hypertensive Heart Disease": {
        "group": "Cardiovascular",
        "description": "Heart problems caused by high blood pressure leading to heart failure.",
        "treatment": "Blood pressure control and lifestyle changes."
    },
    "Hypertension": {
        "group": "Cardiovascular",
        "description": "Chronic high blood pressure increasing the risk of heart disease.",
        "treatment": "Medication, exercise, and dietary changes."
    },
    "Hypoglycemia": {
        "group": "Metabolic",
        "description": "Low blood sugar causing dizziness, sweating, and confusion.",
        "treatment": "Immediate intake of glucose and long-term dietary adjustments."
    }
})
diseases.update({
    "Hypothyroidism": {
        "group": "Other",
        "description": "Underactive thyroid causing fatigue, weight gain, and depression.",
        "treatment": "Thyroid hormone replacement therapy."
    },
    "Hyperthyroidism": {
        "group": "Other",
        "description": "Overactive thyroid causing rapid heartbeat and weight loss.",
        "treatment": "Medication, radioactive iodine, or surgery."
    },
    "Influenza": {
        "group": "Respiratory",
        "description": "Viral infection causing fever, cough, and body aches.",
        "treatment": "Antiviral drugs, rest, and hydration."
    },
    "Kidney Cancer": {
        "group": "Other",
        "description": "Cancer originating in the kidneys causing pain and blood in urine.",
        "treatment": "Surgery, targeted therapy, and immunotherapy."
    },
    "Kidney Disease": {
        "group": "Other",
        "description": "Chronic kidney damage affecting filtration and causing fatigue.",
        "treatment": "Dietary control, dialysis, or transplant."
    },
    "Kidney Disease": {
        "group": "Other",
        "description": "Progressive damage to kidney tissues leading to renal failure.",
        "treatment": "Dialysis, medication, and lifestyle changes."
    },
    "Kidney Cancer": {
        "group": "Other",
        "description": "Malignant tumor in the kidney affecting blood filtration.",
        "treatment": "Surgical removal, chemotherapy, and targeted drugs."
    },
    "Klinefelter Syndrome": {
        "group": "Genetic",
        "description": "Genetic disorder in males causing infertility and hormonal imbalances.",
        "treatment": "Testosterone replacement and supportive care."
    },
    "Liver Cancer": {
        "group": "Other",
        "description": "Cancer affecting the liver leading to abdominal pain and weight loss.",
        "treatment": "Surgery, chemotherapy, and liver transplant."
    },
    "Liver Disease": {
        "group": "Other",
        "description": "Disorders affecting liver function causing jaundice and fatigue.",
        "treatment": "Medications, lifestyle adjustments, and transplant if severe."
    },
    "Lung Cancer": {
        "group": "Respiratory",
        "description": "Malignant tumor in lungs causing breathlessness and coughing blood.",
        "treatment": "Surgery, chemotherapy, and radiation therapy."
    },
    "Lymphoma": {
        "group": "Other",
        "description": "Cancer of the lymphatic system causing swelling and fatigue.",
        "treatment": "Chemotherapy, radiation, and immunotherapy."
    },
    "Malaria": {
        "group": "Other",
        "description": "Parasitic infection transmitted by mosquitoes causing fever and chills.",
        "treatment": "Antimalarial medications and supportive care."
    },
    "Melanoma": {
        "group": "Other",
        "description": "Skin cancer caused by UV exposure leading to dark lesions.",
        "treatment": "Surgery, immunotherapy, and chemotherapy."
    },
    "Measles": {
        "group": "Other",
        "description": "Highly contagious viral infection causing fever and rash.",
        "treatment": "Supportive care and vaccination for prevention."
    },
    "Migraine": {
        "group": "Neurological",
        "description": "Severe headache disorder with sensitivity to light and nausea.",
        "treatment": "Pain relievers, preventive medications, and lifestyle changes."
    },
    "Multiple Sclerosis": {
        "group": "Neurological",
        "description": "Autoimmune disorder affecting the nervous system causing muscle weakness.",
        "treatment": "Immunosuppressive drugs and physical therapy."
    },
    "Myocardial Infarction (Heart Attack)": {
        "group": "Cardiovascular",
        "description": "Blockage of coronary arteries causing chest pain and heart damage.",
        "treatment": "Emergency care, medication, and surgery."
    },
    "Osteoarthritis": {
        "group": "Other",
        "description": "Degenerative joint disease causing pain and stiffness.",
        "treatment": "Pain management, physiotherapy, and surgery."
    },
    "Osteoporosis": {
        "group": "Other",
        "description": "Weakening of bones making them fragile and prone to fractures.",
        "treatment": "Calcium supplements, medication, and weight-bearing exercises."
    },
    "Ovarian Cancer": {
        "group": "Other",
        "description": "Cancer affecting the ovaries causing abdominal swelling and pain.",
        "treatment": "Surgery, chemotherapy, and targeted therapies."
    },
    "Parkinson's Disease": {
        "group": "Neurological",
        "description": "Degenerative disorder causing tremors and movement difficulties.",
        "treatment": "Medication and supportive therapies."
    },
    "Pancreatic Cancer": {
        "group": "Other",
        "description": "Cancer affecting the pancreas causing pain and digestive issues.",
        "treatment": "Surgery, chemotherapy, and palliative care."
    },
    "Pancreatitis": {
        "group": "Other",
        "description": "Inflammation of the pancreas causing abdominal pain and nausea.",
        "treatment": "Dietary adjustments, pain control, and sometimes surgery."
    },
    "Polio": {
        "group": "Other",
        "description": "Viral disease affecting the nervous system causing paralysis.",
        "treatment": "Supportive care and vaccination for prevention."
    },
    "Polycystic Ovary Syndrome (PCOS)": {
        "group": "Other",
        "description": "Hormonal disorder affecting ovaries causing irregular periods and weight gain.",
        "treatment": "Hormonal therapy and lifestyle management."
    },
    "Pneumonia": {
        "group": "Respiratory",
        "description": "Lung infection causing cough, fever, and difficulty breathing.",
        "treatment": "Antibiotics, fluids, and rest."
    },
    "Pneumocystis Pneumonia (PCP)": {
        "group": "Respiratory",
        "description": "Opportunistic lung infection in immunocompromised patients.",
        "treatment": "Antibiotics and immune-supportive care."
    },
    "Pneumothorax": {
        "group": "Respiratory",
        "description": "Collapsed lung causing sudden chest pain and breathlessness.",
        "treatment": "Oxygen therapy, chest tube insertion, or surgery."
    },
    "Prostate Cancer": {
        "group": "Other",
        "description": "Cancer affecting the prostate gland causing urinary issues.",
        "treatment": "Hormone therapy, radiation, and surgery."
    }
})
diseases.update({
    "Psoriasis": {
        "group": "Other",
        "description": "Chronic skin condition causing red, scaly patches.",
        "treatment": "Topical creams, light therapy, and systemic medications."
    },
    "Rabies": {
        "group": "Other",
        "description": "Viral infection transmitted by animal bites affecting the nervous system.",
        "treatment": "Post-exposure vaccination and wound care."
    },
    "Rheumatoid Arthritis": {
        "group": "Other",
        "description": "Autoimmune disorder causing joint pain and inflammation.",
        "treatment": "Anti-inflammatory drugs and physiotherapy."
    },
    "Rubella": {
        "group": "Other",
        "description": "Viral infection causing rash and fever, preventable by vaccine.",
        "treatment": "Supportive care and vaccination."
    },
    "Schizophrenia": {
        "group": "Neurological",
        "description": "Mental disorder affecting thinking and behavior.",
        "treatment": "Antipsychotic medication and counseling."
    },
    "Sepsis": {
        "group": "Other",
        "description": "Life-threatening infection spreading in the bloodstream.",
        "treatment": "Antibiotics and intensive medical care."
    },
    "Sinusitis": {
        "group": "Respiratory",
        "description": "Inflammation of the sinuses causing congestion and pain.",
        "treatment": "Decongestants, antibiotics, and nasal sprays."
    },
    "Sleep Apnea": {
        "group": "Other",
        "description": "Sleep disorder causing interrupted breathing at night.",
        "treatment": "CPAP therapy and lifestyle changes."
    },
    "Stroke": {
        "group": "Neurological",
        "description": "Interruption of blood flow to the brain causing paralysis or speech issues.",
        "treatment": "Emergency care, medication, and rehabilitation."
    },
    "Systemic Lupus Erythematosus": {
        "group": "Other",
        "description": "Autoimmune disease affecting skin, joints, and organs.",
        "treatment": "Steroids, immunosuppressants, and supportive care."
    },
    "Testicular Cancer": {
        "group": "Other",
        "description": "Cancer affecting the testicles causing lumps and discomfort.",
        "treatment": "Surgery, chemotherapy, and radiation."
    },
    "Thyroid Cancer": {
        "group": "Other",
        "description": "Malignant tumor in the thyroid gland causing swelling and hormone imbalance.",
        "treatment": "Surgery, radioactive iodine, and medication."
    },
    "Tonsillitis": {
        "group": "Respiratory",
        "description": "Inflammation of the tonsils causing sore throat and fever.",
        "treatment": "Antibiotics and pain relievers."
    },
    "Tuberculosis": {
        "group": "Respiratory",
        "description": "Bacterial infection affecting lungs causing cough and weight loss.",
        "treatment": "Long-term antibiotic therapy."
    },
    "Turner Syndrome": {
        "group": "Genetic",
        "description": "Genetic condition affecting females leading to short stature and infertility.",
        "treatment": "Hormone therapy and supportive treatments."
    },
    "Typhoid Fever": {
        "group": "Other",
        "description": "Bacterial infection causing high fever and abdominal pain.",
        "treatment": "Antibiotics and hydration."
    },
    "Ulcerative Colitis": {
        "group": "Other",
        "description": "Chronic inflammation of the colon causing diarrhea and abdominal pain.",
        "treatment": "Anti-inflammatory drugs and dietary changes."
    },
    "Urinary Tract Infection (UTI)": {
        "group": "Other",
        "description": "Infection in urinary tract causing burning and frequent urination.",
        "treatment": "Antibiotics and hydration."
    },
    "Williams Syndrome": {
        "group": "Genetic",
        "description": "Genetic disorder causing cardiovascular issues and developmental delays.",
        "treatment": "Supportive care and specialized therapy."
    },
    "Zika Virus": {
        "group": "Other",
        "description": "Virus spread by mosquitoes causing fever and rash.",
        "treatment": "Supportive care and rest."
    }
})
diseases.update({
    "Alzheimer's Disease": {
        "group": "Neurological",
        "description": "Progressive brain disorder causing memory loss and cognitive decline.",
        "treatment": "Medications and supportive care to improve quality of life."
    },
    "Appendicitis": {
        "group": "Other",
        "description": "Inflammation of the appendix causing abdominal pain and fever.",
        "treatment": "Surgical removal of the appendix and antibiotics."
    },
    "Atherosclerosis": {
        "group": "Cardiovascular",
        "description": "Hardening of arteries leading to reduced blood flow.",
        "treatment": "Lifestyle changes, medications, and surgical procedures."
    },
    "Autism Spectrum Disorder (ASD)": {
        "group": "Neurological",
        "description": "Developmental disorder affecting communication and behavior.",
        "treatment": "Behavioral therapy and support programs."
    },
    "Bladder Cancer": {
        "group": "Other",
        "description": "Cancer affecting the bladder causing blood in urine and pain.",
        "treatment": "Surgery, chemotherapy, and immunotherapy."
    },
    "Breast Cancer": {
        "group": "Other",
        "description": "Cancer in breast tissue leading to lumps and changes in shape.",
        "treatment": "Surgery, radiation, and hormone therapy."
    },
    "Cholecystitis": {
        "group": "Other",
        "description": "Inflammation of the gallbladder causing pain and nausea.",
        "treatment": "Surgery and antibiotics."
    },
    "Chickenpox": {
        "group": "Other",
        "description": "Viral infection causing itchy skin rashes and fever.",
        "treatment": "Antihistamines and supportive care."
    },
    "Cholera": {
        "group": "Other",
        "description": "Bacterial infection causing severe diarrhea and dehydration.",
        "treatment": "Oral rehydration salts and antibiotics."
    },
    "Chronic Kidney Disease": {
        "group": "Other",
        "description": "Gradual loss of kidney function causing fluid and waste build-up.",
        "treatment": "Diet management, dialysis, and medications."
    },
    "Chronic Obstructive Pulmonary Disease (COPD)": {
        "group": "Respiratory",
        "description": "Lung disease causing breathing difficulty and chronic cough.",
        "treatment": "Inhalers, oxygen therapy, and pulmonary rehabilitation."
    },
    "Colorectal Cancer": {
        "group": "Other",
        "description": "Cancer affecting the colon or rectum causing digestive issues.",
        "treatment": "Surgery, chemotherapy, and radiation therapy."
    },
    "Conjunctivitis (Pink Eye)": {
        "group": "Other",
        "description": "Inflammation of the eye causing redness and irritation.",
        "treatment": "Antibiotic drops and eye hygiene."
    },
    "Coronary Artery Disease": {
        "group": "Cardiovascular",
        "description": "Narrowing of coronary arteries reducing blood supply to the heart.",
        "treatment": "Medications, lifestyle changes, and surgery."
    },
    "Cystic Fibrosis": {
        "group": "Respiratory",
        "description": "Genetic disorder affecting lungs and digestive system.",
        "treatment": "Chest therapy, medications, and nutritional support."
    },
    "Dementia": {
        "group": "Neurological",
        "description": "Cognitive decline affecting memory and reasoning skills.",
        "treatment": "Medications and cognitive therapy."
    },
    "Diverticulitis": {
        "group": "Other",
        "description": "Inflammation of pouches in the digestive tract causing pain.",
        "treatment": "Antibiotics and dietary management."
    },
    "Down Syndrome": {
        "group": "Genetic",
        "description": "Genetic disorder causing developmental delays and health issues.",
        "treatment": "Supportive care and therapy."
    },
    "Eating Disorders (Anorexia, Bulimia)": {
        "group": "Other",
        "description": "Mental health conditions affecting eating habits and body image.",
        "treatment": "Therapy, nutritional counseling, and medical support."
    },
    "Endometriosis": {
        "group": "Other",
        "description": "Condition where tissue similar to the uterus lining grows outside it.",
        "treatment": "Pain relief, hormonal therapy, and surgery."
    },
    "Epilepsy": {
        "group": "Neurological",
        "description": "Chronic disorder causing seizures and neurological disturbances.",
        "treatment": "Antiepileptic drugs and lifestyle adjustments."
    },
    "Esophageal Cancer": {
        "group": "Other",
        "description": "Cancer in the esophagus causing swallowing difficulties and weight loss.",
        "treatment": "Surgery, chemotherapy, and radiation therapy."
    },
    "Fibromyalgia": {
        "group": "Other",
        "description": "Chronic pain disorder affecting muscles and soft tissues.",
        "treatment": "Pain management and physical therapy."
    },
    "Gastroenteritis": {
        "group": "Other",
        "description": "Inflammation of the stomach and intestines causing vomiting and diarrhea.",
        "treatment": "Hydration and rest."
    },
    "Glaucoma": {
        "group": "Other",
        "description": "Eye condition causing optic nerve damage and vision loss.",
        "treatment": "Eye drops and surgery."
    },
    "Gout": {
        "group": "Other",
        "description": "Form of arthritis causing joint pain due to uric acid buildup.",
        "treatment": "Pain relief and lifestyle management."
    },
    "Hemophilia": {
        "group": "Other",
        "description": "Genetic disorder affecting blood clotting ability.",
        "treatment": "Clotting factor replacement and supportive care."
    },
    "Hemorrhoids": {
        "group": "Other",
        "description": "Swollen blood vessels in the rectum causing pain and bleeding.",
        "treatment": "Topical creams and lifestyle changes."
    },
    "Hepatitis": {
        "group": "Other",
        "description": "Inflammation of the liver causing jaundice and fatigue.",
        "treatment": "Antiviral drugs and supportive care."
    },
    "Hepatitis B": {
        "group": "Other",
        "description": "Viral infection affecting the liver and causing inflammation.",
        "treatment": "Antiviral medication and vaccination."
    }
})
