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
