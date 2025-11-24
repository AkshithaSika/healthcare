from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')  # Change this if your MongoDB server is different
db = client['healthChatbotDB']  # Your database name
collection = db['health_info']  # Your collection name

# Data to be inserted
health_data = [
    {
        "disease": "Common Cold",
        "symptoms": ["sneezing", "runny nose", "sore throat", "cough", "mild fever"],
        "home_remedies": "Drink warm fluids, rest, and use a humidifier. Gargle with salt water and take honey with ginger for soothing throat.",
        "medications": "Over-the-counter medications like paracetamol for fever and pain, and decongestants for nasal congestion.",
        "precautions": "Wash hands frequently, avoid close contact with infected individuals, and maintain good hygiene."
    },
    {
        "disease": "Flu (Influenza)",
        "symptoms": ["fever", "chills", "body aches", "cough", "fatigue"],
        "home_remedies": "Stay hydrated, rest, and consume herbal teas like ginger and chamomile. Use steam inhalation to relieve nasal congestion.",
        "medications": "Antiviral medications may be prescribed in severe cases. Over-the-counter pain relievers like ibuprofen can help with body aches.",
        "precautions": "Get vaccinated annually, avoid crowded places during flu season, and maintain good hygiene."
    },
    {
        "disease": "COVID-19",
        "symptoms": ["fever", "dry cough", "shortness of breath", "loss of taste or smell", "fatigue"],
        "home_remedies": "Stay isolated, rest, and stay hydrated. Use salt water gargles for throat discomfort and try steam inhalation for nasal congestion.",
        "medications": "Paracetamol for fever. In severe cases, consult a healthcare provider for possible antiviral medications.",
        "precautions": "Practice social distancing, wear a mask, wash hands frequently, and avoid touching your face."
    },
    {
        "disease": "Acidity (Acid Reflux)",
        "symptoms": ["heartburn", "sour taste in mouth", "nausea", "bloating"],
        "home_remedies": "Consume cold milk, chew basil leaves, or drink aloe vera juice. Avoid spicy foods and opt for smaller, more frequent meals.",
        "medications": "Antacids like Tums or Rolaids, H2 blockers like ranitidine, or PPIs like omeprazole (use under doctor’s advice).",
        "precautions": "Avoid spicy and fatty foods, don’t lie down immediately after eating, and maintain a healthy weight."
    },
    {
        "disease": "Diarrhea",
        "symptoms": ["loose, watery stools", "abdominal cramps", "bloating", "nausea"],
        "home_remedies": "Drink plenty of fluids like water, oral rehydration salts, and clear broths. Eat bananas, rice, applesauce, and toast (BRAT diet).",
        "medications": "Oral rehydration solutions. In severe cases, anti-diarrheal medications like loperamide may be used under guidance.",
        "precautions": "Avoid dairy, caffeine, and spicy foods. Wash hands thoroughly and ensure food hygiene to prevent infections."
    },
    {
        "disease": "Headache",
        "symptoms": ["throbbing or dull pain in head", "sensitivity to light or sound"],
        "home_remedies": "Apply a cold or warm compress on the forehead. Practice deep breathing or meditation. Stay hydrated.",
        "medications": "Over-the-counter pain relievers like ibuprofen or acetaminophen.",
        "precautions": "Reduce stress, get adequate sleep, and maintain a regular meal schedule to avoid triggering headaches."
    },
    {
        "disease": "Fever",
        "symptoms": ["high body temperature", "chills", "sweating", "headache", "weakness"],
        "home_remedies": "Stay hydrated, rest in a cool environment, and take fever-reducing medications like paracetamol.",
        "medications": "Paracetamol or ibuprofen for fever reduction. Consult a doctor if fever lasts more than 3 days or is very high.",
        "precautions": "Avoid overheating, wear light clothing, and drink plenty of fluids to prevent dehydration."
    },
    {
        "disease": "Cough",
        "symptoms": ["persistent coughing", "throat irritation", "mild chest pain", "excessive mucus production"],
        "home_remedies": "Drink warm honey and lemon water. Use a humidifier and consume ginger tea for soothing the throat.",
        "medications": "Cough syrups or lozenges. If persistent, consult a healthcare provider to rule out other conditions.",
        "precautions": "Avoid smoking and inhaling irritants. Maintain good hygiene by washing hands regularly to prevent spread."
    },
    {
        "disease": "Body Pain",
        "symptoms": ["muscle soreness", "joint pain", "stiffness", "fatigue"],
        "home_remedies": "Take warm baths with Epsom salts, perform gentle stretching exercises, and rest.",
        "medications": "Over-the-counter pain relievers like ibuprofen or acetaminophen.",
        "precautions": "Avoid prolonged sitting or standing, and maintain good posture to prevent body pain."
    },
    {
        "disease": "Physical Activity and Nutrition",
        "symptoms": ["low energy", "poor physical endurance", "obesity", "poor diet choices"],
        "home_remedies": "Incorporate regular physical activity such as walking, cycling, or swimming. Follow a balanced diet with fruits, vegetables, and lean proteins.",
        "medications": "Consult a nutritionist or a doctor for personalized diet plans and physical activity suggestions.",
        "precautions": "Avoid sedentary behavior, limit junk food, and make exercise a part of your daily routine."
    },
    {
        "disease": "Overweight and Obesity",
        "symptoms": ["excess body fat", "shortness of breath", "joint pain", "fatigue", "sleep apnea"],
        "home_remedies": "Adopt a calorie-controlled diet, increase physical activity, and consider weight loss plans with professional guidance.",
        "medications": "Weight-loss medications prescribed by a healthcare provider may be recommended for severe cases.",
        "precautions": "Maintain a balanced diet, exercise regularly, and monitor weight regularly to prevent obesity."
    },
    {
        "disease": "Tobacco Use",
        "symptoms": ["coughing", "wheezing", "shortness of breath", "yellowing teeth", "bad breath"],
        "home_remedies": "Gradually reduce tobacco consumption, seek support groups, and try nicotine replacement therapies.",
        "medications": "Nicotine patches, gums, or prescription medications to help quit smoking.",
        "precautions": "Avoid exposure to secondhand smoke, stay active, and avoid stress triggers that lead to smoking."
    },
    {
        "disease": "Substance Abuse",
        "symptoms": ["cravings", "mood swings", "social withdrawal", "neglect of responsibilities"],
        "home_remedies": "Seek counseling, therapy, and support from groups like AA or NA. Focus on hobbies and healthy activities.",
        "medications": "Medications for withdrawal symptoms or to reduce cravings may be prescribed.",
        "precautions": "Avoid environments that trigger substance use, maintain a support system, and stay committed to sobriety."
    },
    {
        "disease": "HIV/AIDS",
        "symptoms": ["fatigue", "fever", "weight loss", "night sweats", "swollen lymph nodes"],
        "home_remedies": "Get adequate rest, eat a nutritious diet, and avoid stress. Practice safe sex to prevent transmission.",
        "medications": "Antiretroviral therapy (ART) to manage HIV and slow disease progression.",
        "precautions": "Use condoms during sexual activity, avoid sharing needles, and seek regular medical checkups."
    },
    {
        "disease": "Mental Health",
        "symptoms": ["depression", "anxiety", "irritability", "mood swings", "sleep disturbances"],
        "home_remedies": "Practice mindfulness, engage in physical exercise, and maintain a healthy sleep schedule.",
        "medications": "Antidepressants or anti-anxiety medications may be prescribed by a mental health professional.",
        "precautions": "Seek therapy, avoid isolation, and reach out for help when feeling overwhelmed."
    },
    {
        "disease": "Injury and Violence",
        "symptoms": ["cuts", "bruises", "broken bones", "head injuries", "emotional trauma"],
        "home_remedies": "For minor injuries, clean the wound, apply ice to reduce swelling, and keep it elevated.",
        "medications": "Pain relievers like ibuprofen or acetaminophen for pain management. Seek professional medical care for severe injuries.",
        "precautions": "Wear protective gear during activities, drive safely, and avoid risky behaviors."
    },
    {
        "disease": "Environmental Quality",
        "symptoms": ["respiratory issues", "allergies", "skin irritations", "fatigue"],
        "home_remedies": "Avoid polluted areas, use air purifiers, and maintain proper ventilation in living spaces.",
        "medications": "Inhalers or allergy medications may be needed for those with asthma or environmental allergies.",
        "precautions": "Limit exposure to air pollutants, ensure proper waste management, and maintain good hygiene."
    },
    {
        "disease": "Immunization and Vaccination",
        "symptoms": ["protection against infectious diseases"],
        "home_remedies": "Ensure timely vaccinations as per the immunization schedule.",
        "medications": "Vaccines to prevent diseases like measles, polio, and flu.",
        "precautions": "Follow the vaccination schedule, get booster shots, and consult a healthcare provider for concerns."
    }

    # Add the rest of your health_data entries here...
]

# Insert the data into the collection
collection.insert_many(health_data)

print("Data has been successfully inserted into MongoDB!")
