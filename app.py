
import streamlit as st
import time
import tensorflow as tf
import numpy as np
from PIL import Image
from pathlib import Path
from datetime import datetime
import json
import urllib.parse
import urllib.request
import streamlit_authenticator as stauth
# =========================================================
# PLANT SENSE AI - COMPLETE APPLICATION
# =========================================================

st.set_page_config(
    page_title="Plant Sense AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / "plant_history.json"


# =========================================================
# DESIGN - PLANT SENSE AI BOTANICAL THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

:root {
    --background: #F7F6F0;
    --surface: #FFFFFF;
    --sidebar: #E8EEE3;
    --primary: #547F61;
    --primary-hover: #41694D;
    --heading: #293B31;
    --body: #3F4B43;
    --border: #DCE5D8;
    --beige: #F0EBDD;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: var(--background) !important;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

h1, h2, h3, h4, h5, h6 {
    color: var(--heading) !important;
    font-family: 'Playfair Display', serif !important;
}

p, li, label, .stMarkdown {
    color: var(--body);
}

/* Main hero */
.hero {
    background: var(--surface) !important;
    color: var(--heading) !important;
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 45px 25px;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1, .hero p {
    color: var(--heading) !important;
}

/* Cards */
.section-card,
.book-page {
    background: var(--surface) !important;
    color: var(--body) !important;
    border: 1px solid var(--border) !important;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 14px;
}

.section-card h3,
.book-heading {
    color: var(--heading) !important;
}

.section-card p,
.book-page p {
    color: var(--body) !important;
}
/* Bright text for Greenpedia book */
.book-page,
.book-page p,
.book-page li,
.book-page span,
.book-page div {
    color: #FFFFFF !important;
}

.book-page h1,
.book-page h2,
.book-page h3,
.book-page h4 {
    color: #FFF4D6 !important;
}

.book-heading {
    color: #FFF4D6 !important;
}
/* Sidebar */
[data-testid="stSidebar"] {
    background: var(--sidebar) !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: var(--heading) !important;
}

/* Buttons */
.stButton > button {
    background: var(--primary) !important;
    color: white !important;
    border: 1px solid var(--primary) !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

.stButton > button p,
.stButton > button span {
    color: white !important;
}

.stButton > button:hover {
    background: var(--primary-hover) !important;
    border-color: var(--primary-hover) !important;
}

/* Login and information boxes */
[data-testid="stAlert"] {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {
    color: var(--body) !important;
}

/* Input fields */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input {
    background: white !important;
    color: var(--heading) !important;
    border: 1px solid #C9D8C6 !important;
    border-radius: 9px !important;
}

/* Dropdowns */
[data-baseweb="select"] > div {
    background: white !important;
    color: var(--heading) !important;
    border-color: #C9D8C6 !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: white !important;
    border: 1px dashed #A9BDA5 !important;
    border-radius: 12px !important;
    padding: 12px;
}

/* Dividers and captions */
hr {
    border-color: var(--border) !important;
}

[data-testid="stCaptionContainer"] {
    color: #657267 !important;
}

.small-note {
    color: #657267 !important;
}

/* Mobile */
@media (max-width: 600px) {
    .hero {
        padding: 30px 15px;
    }

    .section-card,
    .book-page {
        padding: 16px;
    }

    .stButton > button {
        min-height: 44px;
    }
}
</style>
""", unsafe_allow_html=True)














# =========================================================
# LANGUAGE SUPPORT
# =========================================================
LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "kn"
}

PLANT_TRANSLATIONS = {
    "hi": {
        "Shoot borers and aphids": "तना छेदक कीट और माहू",
        "Brinjal is also called eggplant or aubergine.": "बैंगन को अंग्रेज़ी में एगप्लांट या ऑबर्जीन भी कहते हैं।",
        "Support branches carrying heavy fruits.": "भारी फलों वाली शाखाओं को सहारा दें।",
        "Growing in shade.": "छाया में उगाना।"
    },
    "kn": {
        "Shoot borers and aphids": "ಕಾಂಡ ಕೊರೆಯುವ ಕೀಟಗಳು ಮತ್ತು ಹೇನುಗಳು",
        "Brinjal is also called eggplant or aubergine.": "ಬದನೆಕಾಯಿಯನ್ನು ಇಂಗ್ಲಿಷ್‌ನಲ್ಲಿ ಎಗ್‌ಪ್ಲಾಂಟ್ ಅಥವಾ ಆಬರ್ಜಿನ್ ಎಂದೂ ಕರೆಯುತ್ತಾರೆ.",
        "Support branches carrying heavy fruits.": "ಭಾರವಾದ ಹಣ್ಣುಗಳನ್ನು ಹೊರುವ ಕೊಂಬೆಗಳಿಗೆ ಆಧಾರ ನೀಡಿ.",
        "Growing in shade.": "ನೆರಳಿನಲ್ಲಿ ಬೆಳೆಸುವುದು."
    }
}

UI = {
    "English": {
        "tagline": "Your personal plant companion",
        "menu": "MAIN MENU",
        "home": "Home",
        "scanner": "AI Plant Scanner",
        "greenpedia": "Greenpedia",
        "journey": "Plant Journey",
        "assistant": "Plant Care Assistant",
        "language": "Language",
        "welcome": "Welcome to Your Green World",
        "welcome_text": "Discover plants, understand their health and learn how to care for them.",
        "journey_title": "Your Plant Care Journey",
        "scanner_desc": "Upload a leaf image and explore possible health issues.",
        "green_desc": "Explore plants and discover detailed care information.",
        "care_desc": "Get simple guidance for taking care of plants.",
        "knowledge": "A little plant knowledge goes a long way 🌿",
        "knowledge_text": "Healthy plants need the right balance of sunlight, water, soil and regular care.",
        "search": "Search for a plant",
        "search_hint": "Try Rose, Tulsi, Aloe Vera...",
        "plants_available": "plants available",
        "explore": "Explore",
        "back": "⬅ Back to Greenpedia",
        "profile": "Complete Plant Profile",
        "about": "About the plant",
        "family": "Plant Family",
        "type": "Plant Type",
        "origin": "Origin",
        "description": "Description",
        "sunlight": "Sunlight Requirements",
        "watering": "Watering Guide",
        "soil": "Soil Requirements",
        "temperature": "Temperature",
        "humidity": "Humidity",
        "fertilizer": "Fertilizer",
        "maintenance": "Maintenance and Pruning",
        "propagation": "Propagation",
        "flowering": "Flowering",
        "pests": "Common Pests",
        "diseases": "Common Diseases",
        "prevention": "Disease Prevention",
        "mistakes": "Common Mistakes",
        "facts": "Interesting Facts",
        "variation": "Plant care can vary with the season, local climate, plant variety and growing conditions.",
        "no_plant": "No plant found. Try another name.",
        "scanner_intro": "Upload a clear picture of a plant leaf to explore possible disease patterns.",
        "supported": "The expanded model covers 38 categories across 14 crops. It can only identify categories included in its training dataset.",
        "upload": "Upload a plant image",
        "analyse": "🌿 Analyse Plant",
        "model_missing": "The trained model file was not found. Place your existing .keras or .h5 model in the same folder as app.py.",
        "analysis_done": "Analysis completed!",
        "results": "Plant Analysis Results",
        "plant": "Plant",
        "prediction": "Prediction",
        "score": "Model score",
        "disclaimer": "This is an AI-based prediction, not a confirmed plant disease diagnosis.",
        "recommendations": "General Care Recommendations",
        "recommendation_text": "Provide suitable sunlight. Avoid overwatering. Remove badly damaged leaves using clean tools. Maintain good airflow. Seek expert guidance if symptoms continue.",
        "journey_intro": "Your saved plant scan records will appear here.",
        "saved": "saved records",
        "clear": "Clear Plant Journey",
        "empty_history": "No plant records yet. Visit AI Plant Scanner to create your first record.",
        "choose": "Choose a plant",
        "assistant_intro": "Choose a plant to get simple care guidance.",
        "green_footer": "Growing a greener tomorrow.",
        "footer_words": "Discover • Understand • Care",
        "no_model_match": "The model output does not match the configured class names. Check the model's training class order.",
        "error": "Analysis could not be completed.",
        "unknown": "Not available",
        "healthy": "Healthy",
        "not_detected": "No disease pattern was detected by the model.",
        "date": "Date",
        "result": "Result"
    },

    "Hindi": {
        "tagline": "आपका व्यक्तिगत पौधा साथी",
        "menu": "मुख्य मेनू",
        "home": "होम",
        "scanner": "AI पौधा स्कैनर",
        "greenpedia": "ग्रीनपीडिया",
        "journey": "पौधों की यात्रा",
        "assistant": "पौधों की देखभाल सहायक",
        "language": "भाषा",
        "welcome": "आपकी हरित दुनिया में स्वागत है",
        "welcome_text": "पौधों को जानें, उनका स्वास्थ्य समझें और उनकी देखभाल करना सीखें।",
        "journey_title": "आपकी पौधों की देखभाल यात्रा",
        "scanner_desc": "पत्ती की तस्वीर अपलोड करके संभावित समस्याओं को जानें।",
        "green_desc": "पौधों और उनकी देखभाल की विस्तृत जानकारी पढ़ें।",
        "care_desc": "पौधों की देखभाल के लिए आसान सुझाव पाएँ।",
        "knowledge": "पौधों की थोड़ी जानकारी बहुत काम आती है 🌿",
        "knowledge_text": "स्वस्थ पौधों के लिए सही धूप, पानी, मिट्टी और नियमित देखभाल जरूरी है।",
        "search": "पौधे का नाम खोजें",
        "search_hint": "गुलाब, तुलसी, एलोवेरा खोजें...",
        "plants_available": "पौधे उपलब्ध हैं",
        "explore": "जानें",
        "back": "⬅ ग्रीनपीडिया पर वापस जाएँ",
        "profile": "पौधे की पूरी जानकारी",
        "about": "पौधे के बारे में",
        "family": "पौधे का परिवार",
        "type": "पौधे का प्रकार",
        "origin": "उत्पत्ति",
        "description": "विवरण",
        "sunlight": "धूप की आवश्यकता",
        "watering": "पानी देने का तरीका",
        "soil": "मिट्टी की आवश्यकता",
        "temperature": "तापमान",
        "humidity": "नमी",
        "fertilizer": "खाद",
        "maintenance": "देखभाल और छँटाई",
        "propagation": "नया पौधा उगाना",
        "flowering": "फूल आना",
        "pests": "आम कीट",
        "diseases": "आम बीमारियाँ",
        "prevention": "बीमारियों से बचाव",
        "mistakes": "आम गलतियाँ",
        "facts": "रोचक तथ्य",
        "variation": "पौधों की देखभाल मौसम, स्थानीय जलवायु, किस्म और उगाने की परिस्थितियों के अनुसार बदल सकती है।",
        "no_plant": "पौधा नहीं मिला। दूसरा नाम खोजें।",
        "scanner_intro": "संभावित बीमारी के संकेत जानने के लिए पत्ती की साफ तस्वीर अपलोड करें।",
"supported": "यह विस्तारित मॉडल 14 फसलों की 38 श्रेणियों को पहचानता है। यह केवल अपने प्रशिक्षण डेटा में शामिल श्रेणियों की पहचान कर सकता है।",
        "upload": "पौधे की तस्वीर अपलोड करें",
        "analyse": "🌿 पौधे का विश्लेषण करें",
        "model_missing": "प्रशिक्षित मॉडल नहीं मिला। अपनी .keras या .h5 मॉडल फाइल app.py के साथ उसी फ़ोल्डर में रखें।",
        "analysis_done": "विश्लेषण पूरा हुआ!",
        "results": "पौधे के विश्लेषण के परिणाम",
        "plant": "पौधा",
        "prediction": "अनुमान",
        "score": "मॉडल स्कोर",
        "disclaimer": "यह AI आधारित अनुमान है, पौधे की बीमारी की पुष्टि नहीं।",
        "recommendations": "सामान्य देखभाल सुझाव",
        "recommendation_text": "उचित धूप दें। अधिक पानी न दें। खराब पत्तियों को साफ औजारों से हटाएँ। हवा का अच्छा प्रवाह रखें। समस्या जारी रहने पर विशेषज्ञ की सलाह लें।",
        "journey_intro": "आपके सहेजे गए पौधों के स्कैन यहाँ दिखाई देंगे।",
        "saved": "रिकॉर्ड सहेजे गए",
        "clear": "पौधों की यात्रा मिटाएँ",
        "empty_history": "अभी कोई रिकॉर्ड नहीं है। पहला रिकॉर्ड बनाने के लिए AI स्कैनर का उपयोग करें।",
        "choose": "एक पौधा चुनें",
        "assistant_intro": "देखभाल की आसान जानकारी पाने के लिए पौधा चुनें।",
        "green_footer": "आइए, हरित भविष्य बनाएँ।",
        "footer_words": "जानें • समझें • देखभाल करें",
        "no_model_match": "मॉडल का परिणाम निर्धारित वर्गों से मेल नहीं खाता। प्रशिक्षण के वर्ग क्रम की जाँच करें।",
        "error": "विश्लेषण पूरा नहीं हो सका।",
        "unknown": "उपलब्ध नहीं",
        "healthy": "स्वस्थ",
        "not_detected": "मॉडल ने बीमारी का कोई संकेत नहीं पहचाना।",
        "date": "तारीख",
        "result": "परिणाम"
    },

    "Kannada": {
        "tagline": "ನಿಮ್ಮ ವೈಯಕ್ತಿಕ ಸಸ್ಯ ಸಂಗಾತಿ",
        "menu": "ಮುಖ್ಯ ಮೆನು",
        "home": "ಮುಖಪುಟ",
        "scanner": "AI ಸಸ್ಯ ಸ್ಕ್ಯಾನರ್",
        "greenpedia": "ಗ್ರೀನ್‌ಪೀಡಿಯಾ",
        "journey": "ಸಸ್ಯಗಳ ಪ್ರಯಾಣ",
        "assistant": "ಸಸ್ಯ ಆರೈಕೆ ಸಹಾಯಕ",
        "language": "ಭಾಷೆ",
        "welcome": "ನಿಮ್ಮ ಹಸಿರು ಜಗತ್ತಿಗೆ ಸ್ವಾಗತ",
        "welcome_text": "ಸಸ್ಯಗಳನ್ನು ತಿಳಿಯಿರಿ, ಅವುಗಳ ಆರೋಗ್ಯವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ ಮತ್ತು ಆರೈಕೆ ಮಾಡುವುದನ್ನು ಕಲಿಯಿರಿ.",
        "journey_title": "ನಿಮ್ಮ ಸಸ್ಯ ಆರೈಕೆ ಪ್ರಯಾಣ",
        "scanner_desc": "ಎಲೆಯ ಚಿತ್ರವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ ಸಂಭವನೀಯ ಸಮಸ್ಯೆಗಳನ್ನು ತಿಳಿಯಿರಿ.",
        "green_desc": "ಸಸ್ಯಗಳು ಮತ್ತು ಅವುಗಳ ಆರೈಕೆಯ ಬಗ್ಗೆ ವಿವರವಾಗಿ ತಿಳಿಯಿರಿ.",
        "care_desc": "ಸಸ್ಯಗಳ ಆರೈಕೆಗೆ ಸರಳ ಸಲಹೆಗಳನ್ನು ಪಡೆಯಿರಿ.",
        "knowledge": "ಸಸ್ಯಗಳ ಬಗ್ಗೆ ಸ್ವಲ್ಪ ಜ್ಞಾನವೂ ಬಹಳ ಉಪಯುಕ್ತ 🌿",
        "knowledge_text": "ಆರೋಗ್ಯಕರ ಸಸ್ಯಗಳಿಗೆ ಸರಿಯಾದ ಸೂರ್ಯನ ಬೆಳಕು, ನೀರು, ಮಣ್ಣು ಮತ್ತು ನಿಯಮಿತ ಆರೈಕೆ ಅಗತ್ಯ.",
        "search": "ಸಸ್ಯವನ್ನು ಹುಡುಕಿ",
        "search_hint": "ಗುಲಾಬಿ, ತುಳಸಿ, ಅಲೋವೆರಾ ಹುಡುಕಿ...",
        "plants_available": "ಸಸ್ಯಗಳು ಲಭ್ಯವಿವೆ",
        "explore": "ವೀಕ್ಷಿಸಿ",
        "back": "⬅ ಗ್ರೀನ್‌ಪೀಡಿಯಾಕ್ಕೆ ಹಿಂತಿರುಗಿ",
        "profile": "ಸಸ್ಯದ ಸಂಪೂರ್ಣ ಮಾಹಿತಿ",
        "about": "ಸಸ್ಯದ ಬಗ್ಗೆ",
        "family": "ಸಸ್ಯ ಕುಟುಂಬ",
        "type": "ಸಸ್ಯದ ಪ್ರಕಾರ",
        "origin": "ಮೂಲಸ್ಥಾನ",
        "description": "ವಿವರಣೆ",
        "sunlight": "ಸೂರ್ಯನ ಬೆಳಕು",
        "watering": "ನೀರು ಹಾಕುವ ವಿಧಾನ",
        "soil": "ಮಣ್ಣಿನ ಅವಶ್ಯಕತೆ",
        "temperature": "ತಾಪಮಾನ",
        "humidity": "ತೇವಾಂಶ",
        "fertilizer": "ಗೊಬ್ಬರ",
        "maintenance": "ನಿರ್ವಹಣೆ ಮತ್ತು ಕತ್ತರಿಸುವಿಕೆ",
        "propagation": "ಹೊಸ ಸಸ್ಯ ಬೆಳೆಸುವುದು",
        "flowering": "ಹೂಬಿಡುವಿಕೆ",
        "pests": "ಸಾಮಾನ್ಯ ಕೀಟಗಳು",
        "diseases": "ಸಾಮಾನ್ಯ ರೋಗಗಳು",
        "prevention": "ರೋಗ ತಡೆಗಟ್ಟುವಿಕೆ",
        "mistakes": "ಸಾಮಾನ್ಯ ತಪ್ಪುಗಳು",
        "facts": "ಆಸಕ್ತಿದಾಯಕ ಸಂಗತಿಗಳು",
        "variation": "ಸಸ್ಯದ ಆರೈಕೆ ಋತು, ಸ್ಥಳೀಯ ಹವಾಮಾನ, ಸಸ್ಯದ ಪ್ರಭೇದ ಮತ್ತು ಬೆಳೆಯುವ ಪರಿಸ್ಥಿತಿಗಳ ಮೇಲೆ ಬದಲಾಗಬಹುದು.",
        "no_plant": "ಸಸ್ಯ ಕಂಡುಬಂದಿಲ್ಲ. ಬೇರೆ ಹೆಸರನ್ನು ಹುಡುಕಿ.",
        "scanner_intro": "ಸಂಭವನೀಯ ರೋಗದ ಲಕ್ಷಣಗಳನ್ನು ತಿಳಿಯಲು ಎಲೆಯ ಸ್ಪಷ್ಟ ಚಿತ್ರವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ.",
"supported": "ಈ ವಿಸ್ತರಿತ ಮಾದರಿಯು 14 ಬೆಳೆಗಳ 38 ವರ್ಗಗಳನ್ನು ಒಳಗೊಂಡಿದೆ. ತರಬೇತಿ ಡೇಟಾದಲ್ಲಿರುವ ವರ್ಗಗಳನ್ನು ಮಾತ್ರ ಗುರುತಿಸಬಹುದು.",
        "upload": "ಸಸ್ಯದ ಚಿತ್ರವನ್ನು ಅಪ್‌ಲೋಡ್ ಮಾಡಿ",
        "analyse": "🌿 ಸಸ್ಯವನ್ನು ವಿಶ್ಲೇಷಿಸಿ",
        "model_missing": "ತರಬೇತಿ ಪಡೆದ ಮಾದರಿ ಕಂಡುಬಂದಿಲ್ಲ. ನಿಮ್ಮ .keras ಅಥವಾ .h5 ಮಾದರಿಯನ್ನು app.py ಇರುವ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಇರಿಸಿ.",
        "analysis_done": "ವಿಶ್ಲೇಷಣೆ ಪೂರ್ಣಗೊಂಡಿದೆ!",
        "results": "ಸಸ್ಯ ವಿಶ್ಲೇಷಣೆಯ ಫಲಿತಾಂಶಗಳು",
        "plant": "ಸಸ್ಯ",
        "prediction": "ಮುನ್ಸೂಚನೆ",
        "score": "ಮಾದರಿ ಸ್ಕೋರ್",
        "disclaimer": "ಇದು AI ಆಧಾರಿತ ಮುನ್ಸೂಚನೆ ಮಾತ್ರ; ದೃಢೀಕೃತ ಸಸ್ಯ ರೋಗ ನಿರ್ಣಯವಲ್ಲ.",
        "recommendations": "ಸಾಮಾನ್ಯ ಆರೈಕೆ ಸಲಹೆಗಳು",
        "recommendation_text": "ಸೂಕ್ತ ಸೂರ್ಯನ ಬೆಳಕನ್ನು ಒದಗಿಸಿ. ಅತಿಯಾಗಿ ನೀರು ಹಾಕಬೇಡಿ. ಹಾನಿಗೊಂಡ ಎಲೆಗಳನ್ನು ಸ್ವಚ್ಛ ಉಪಕರಣಗಳಿಂದ ತೆಗೆದುಹಾಕಿ. ಗಾಳಿಯ ಸಂಚಾರ ಇರಲಿ. ಸಮಸ್ಯೆ ಮುಂದುವರಿದರೆ ತಜ್ಞರ ಸಲಹೆ ಪಡೆಯಿರಿ.",
        "journey_intro": "ನೀವು ಉಳಿಸಿದ ಸಸ್ಯ ಸ್ಕ್ಯಾನ್ ದಾಖಲೆಗಳು ಇಲ್ಲಿ ಕಾಣಿಸುತ್ತವೆ.",
        "saved": "ದಾಖಲೆಗಳು ಉಳಿಸಲಾಗಿದೆ",
        "clear": "ಸಸ್ಯಗಳ ಪ್ರಯಾಣವನ್ನು ಅಳಿಸಿ",
        "empty_history": "ಇನ್ನೂ ಯಾವುದೇ ದಾಖಲೆಗಳಿಲ್ಲ. ಮೊದಲ ದಾಖಲೆಯನ್ನು ರಚಿಸಲು AI ಸ್ಕ್ಯಾನರ್ ಬಳಸಿ.",
        "choose": "ಸಸ್ಯವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "assistant_intro": "ಸರಳ ಆರೈಕೆ ಸಲಹೆಗಳನ್ನು ಪಡೆಯಲು ಸಸ್ಯವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",
        "green_footer": "ಹಸಿರು ಭವಿಷ್ಯವನ್ನು ಬೆಳೆಸೋಣ.",
        "footer_words": "ತಿಳಿಯಿರಿ • ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ • ಆರೈಕೆಮಾಡಿ",
        "no_model_match": "ಮಾದರಿಯ ಫಲಿತಾಂಶವು ನಿರ್ದಿಷ್ಟ ವರ್ಗಗಳಿಗೆ ಹೊಂದಿಕೆಯಾಗುವುದಿಲ್ಲ. ತರಬೇತಿ ವರ್ಗಗಳ ಕ್ರಮವನ್ನು ಪರಿಶೀಲಿಸಿ.",
        "error": "ವಿಶ್ಲೇಷಣೆ ಪೂರ್ಣಗೊಳಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ.",
        "unknown": "ಲಭ್ಯವಿಲ್ಲ",
        "healthy": "ಆರೋಗ್ಯಕರ",
        "not_detected": "ಮಾದರಿಯು ಯಾವುದೇ ರೋಗದ ಲಕ್ಷಣವನ್ನು ಗುರುತಿಸಿಲ್ಲ.",
        "date": "ದಿನಾಂಕ",
        "result": "ಫಲಿತಾಂಶ"
    }
}

def T(key):
    return UI[st.session_state.language].get(key, key)


# Translate plant descriptions and other database information.
# This uses Google's public translation endpoint and needs internet.
@st.cache_data(show_spinner=False, ttl=86400)
def translate_text(text, target):
    if not text or target == "en":
        return text

    try:
        query = urllib.parse.urlencode({
            "client": "gtx",
            "sl": "en",
            "tl": target,
            "dt": "t",
            "q": text
        })

        url = "https://translate.googleapis.com/translate_a/single?" + query

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(request, timeout=8) as response:
            result = json.loads(response.read().decode("utf-8"))

        return "".join(part[0] for part in result[0] if part[0])

    except Exception:
        return text

def localize(text):
    text = str(text)
    language = LANGUAGES[st.session_state.language]

    if language == "en":
        return text

    corrected = PLANT_TRANSLATIONS.get(language, {}).get(text)

    if corrected:
        return corrected

    return translate_text(text, language)


# =========================================================
# PLANT DATABASE
# =========================================================

def plant(scientific, family, kind, origin, description,
          sunlight, watering, soil, temperature, humidity,
          fertilizer, maintenance, propagation, flowering,
          pests, diseases, prevention, mistakes, facts):

    return {
        "scientific": scientific,
        "family": family,
        "type": kind,
        "origin": origin,
        "description": description,
        "sunlight": sunlight,
        "watering": watering,
        "soil": soil,
        "temperature": temperature,
        "humidity": humidity,
        "fertilizer": fertilizer,
        "maintenance": maintenance,
        "propagation": propagation,
        "flowering": flowering,
        "pests": pests,
        "diseases": diseases,
        "prevention": prevention,
        "mistakes": mistakes,
        "facts": facts
    }


PLANTS = {
    "Money Plant": plant(
        "Epipremnum aureum", "Araceae", "Indoor climbing plant",
        "French Polynesia",
        "A popular indoor plant with heart-shaped green leaves.",
        "Bright indirect light; tolerates lower light.",
        "Water when the top 2–3 cm of soil becomes dry.",
        "Loose, well-draining potting mix.", "18–30°C",
        "Average indoor humidity.",
        "Balanced liquid fertilizer occasionally during active growth.",
        "Trim long vines and remove yellow leaves.",
        "Stem cuttings with a node.", "Rarely flowers indoors.",
        "Mealybugs, spider mites and scale insects.",
        "Root rot from excess water.",
        "Use drainage holes and avoid soggy soil.",
        "Overwatering and harsh afternoon sunlight.",
        "Its vines can grow several metres long."
    ),

    "Snake Plant": plant(
        "Dracaena trifasciata", "Asparagaceae", "Indoor succulent",
        "West Africa",
        "A hardy plant with upright, sword-shaped leaves.",
        "Low to bright indirect light.",
        "Let soil dry completely before watering.",
        "Sandy, well-draining soil.", "18–30°C",
        "Normal indoor humidity.",
        "Occasional diluted balanced fertilizer.",
        "Remove damaged leaves.",
        "Leaf cuttings or separating offsets.",
        "Mature plants may produce fragrant flowers.",
        "Mealybugs and scale insects.", "Root rot.",
        "Avoid overwatering.", "Watering too frequently.",
        "Its thick leaves store water."
    ),

    "Spider Plant": plant(
        "Chlorophytum comosum", "Asparagaceae",
        "Indoor ornamental plant", "Southern Africa",
        "A leafy plant with long striped leaves and baby plants.",
        "Bright indirect light.",
        "Water when the upper soil starts drying.",
        "Well-draining potting mix.", "15–30°C",
        "Moderate humidity.",
        "Balanced liquid fertilizer during growing months.",
        "Remove dry leaves and leaf tips.",
        "Plant baby offshoots in separate pots.",
        "Produces tiny white flowers.",
        "Aphids, mealybugs and spider mites.", "Root rot.",
        "Provide drainage and avoid waterlogging.",
        "Strong direct sunlight.",
        "It produces baby plants on hanging stems."
    ),

    "Peace Lily": plant(
        "Spathiphyllum wallisii", "Araceae",
        "Flowering indoor plant", "Central and South America",
        "An indoor plant with dark green leaves and white flower-like structures.",
        "Medium to bright indirect light.",
        "Water when the top layer begins to dry.",
        "Moisture-retaining but well-draining soil.",
        "18–29°C", "Moderate to high humidity.",
        "Diluted balanced fertilizer during active growth.",
        "Remove faded flowers and yellow leaves.",
        "Divide mature plants.", "Produces white spathes.",
        "Mealybugs and spider mites.",
        "Root rot and leaf spots.",
        "Avoid waterlogging.",
        "Allowing soil to remain completely dry for long periods.",
        "The white flower-like part is a modified leaf."
    ),

    "Rose": plant(
        "Rosa species", "Rosaceae", "Flowering shrub",
        "Asia, Europe and North America",
        "A popular flowering plant known for colourful fragrant flowers.",
        "Around 6 hours of direct sunlight.",
        "Water near the base when upper soil starts drying.",
        "Fertile, well-draining soil.", "15–30°C",
        "Moderate humidity with airflow.",
        "Balanced flowering-plant fertilizer.",
        "Prune dead branches and faded flowers.",
        "Stem cuttings or grafting.",
        "Many varieties flower repeatedly.",
        "Aphids, thrips and spider mites.",
        "Powdery mildew and black spot.",
        "Water at the base and maintain airflow.",
        "Insufficient sunlight and overcrowding.",
        "Roses belong to the Rosaceae family."
    ),

    "Sunflower": plant(
        "Helianthus annuus", "Asteraceae", "Flowering annual",
        "North America",
        "A tall flowering plant with large yellow flower heads.",
        "Full direct sunlight.",
        "Water regularly, especially during dry weather.",
        "Fertile, well-draining soil.", "18–30°C",
        "Moderate humidity.", "Compost or balanced fertilizer.",
        "Support tall varieties if needed.", "Seeds.",
        "Produces large yellow flower heads.",
        "Aphids and caterpillars.",
        "Downy mildew and leaf spots.",
        "Avoid overcrowding and waterlogging.",
        "Growing in too much shade.",
        "Young sunflower heads often track the sun."
    ),

    "Hibiscus": plant(
        "Hibiscus rosa-sinensis", "Malvaceae", "Flowering shrub",
        "Asia",
        "A tropical shrub with large colourful flowers.",
        "Bright sunlight, preferably several hours daily.",
        "Water when the upper soil begins drying.",
        "Rich, well-draining soil.", "18–32°C",
        "Moderate to high humidity.",
        "Balanced flowering fertilizer.",
        "Prune lightly to encourage branching.",
        "Stem cuttings.", "Large flowers in many colours.",
        "Aphids, whiteflies and mealybugs.",
        "Leaf spots and root rot.",
        "Maintain airflow and avoid waterlogging.",
        "Too little sunlight.",
        "Hibiscus flowers are used in some traditional drinks."
    ),

    "Jasmine": plant(
        "Jasminum sambac", "Oleaceae", "Flowering shrub",
        "South and Southeast Asia",
        "A fragrant flowering plant popular in gardens.",
        "Bright light and some direct sunlight.",
        "Water when the upper soil dries slightly.",
        "Well-draining fertile soil.", "18–32°C",
        "Moderate humidity.",
        "Balanced fertilizer during growing season.",
        "Prune after flowering.", "Stem cuttings.",
        "Produces fragrant white flowers.",
        "Aphids and spider mites.",
        "Leaf spots and root rot.",
        "Avoid excessive watering.",
        "Keeping it in deep shade.",
        "Its flowers are valued for their fragrance."
    ),

    "Tulsi": plant(
        "Ocimum tenuiflorum", "Lamiaceae", "Aromatic herb",
        "Indian subcontinent",
        "A popular aromatic plant commonly grown in Indian homes.",
        "Around 4–6 hours of sunlight.",
        "Water when the top soil begins drying.",
        "Well-draining soil with organic matter.",
        "20–32°C", "Moderate humidity.",
        "Compost occasionally.",
        "Pinch growing tips to encourage branching.",
        "Seeds or stem cuttings.",
        "Produces small flower spikes.",
        "Aphids and whiteflies.",
        "Leaf spots and root rot.",
        "Provide sunlight and good drainage.",
        "Keeping soil constantly wet.",
        "Tulsi is also known as holy basil."
    ),

    "Aloe Vera": plant(
        "Aloe vera", "Asphodelaceae", "Succulent",
        "Arabian Peninsula",
        "A succulent with thick leaves that store water.",
        "Bright light and some direct sunlight.",
        "Allow soil to dry fully between watering.",
        "Sandy, very well-draining soil.", "18–30°C",
        "Low to moderate humidity.",
        "Very occasional succulent fertilizer.",
        "Remove dry outer leaves.",
        "Offsets or baby plants.",
        "Mature plants can produce flower stalks.",
        "Scale insects and mealybugs.", "Root rot.",
        "Use drainage holes and avoid excess water.",
        "Frequent watering.",
        "Its leaves contain a clear gel."
    ),

    "Neem": plant(
        "Azadirachta indica", "Meliaceae", "Evergreen tree",
        "Indian subcontinent",
        "A hardy tropical tree with many traditional uses.",
        "Full sunlight.",
        "Water young plants regularly; established trees tolerate dry periods.",
        "Well-draining soil.", "20–35°C",
        "Tolerates dry conditions.", "Compost when needed.",
        "Prune dead branches.", "Seeds.",
        "Small white fragrant flowers.",
        "Scale insects and caterpillars.",
        "Leaf spots and root problems.",
        "Avoid waterlogging.",
        "Keeping mature trees in small pots.",
        "Neem is widely grown in tropical regions."
    ),

    "Mint": plant(
        "Mentha spicata", "Lamiaceae", "Aromatic herb",
        "Europe and Asia",
        "A fast-growing herb with fragrant leaves.",
        "Partial sunlight to bright light.",
        "Keep soil lightly moist, not waterlogged.",
        "Rich, moisture-retaining soil with drainage.",
        "15–30°C", "Moderate to high humidity.",
        "Compost occasionally.",
        "Trim regularly to encourage fresh growth.",
        "Stem cuttings or division.",
        "Produces small flower spikes.",
        "Aphids and spider mites.",
        "Rust and leaf spots.",
        "Provide airflow and avoid soggy soil.",
        "Allowing the soil to dry out completely.",
        "Mint spreads quickly through underground stems."
    ),

    "Tomato": plant(
        "Solanum lycopersicum", "Solanaceae",
        "Fruit-bearing vegetable", "South America",
        "A popular garden plant grown for its edible fruits.",
        "6–8 hours of sunlight.",
        "Water consistently near the soil.",
        "Fertile, well-draining soil.", "18–30°C",
        "Moderate humidity.", "Balanced vegetable fertilizer.",
        "Support plants and remove damaged leaves.",
        "Seeds or seedlings.", "Produces yellow flowers.",
        "Whiteflies, aphids and caterpillars.",
        "Early blight, late blight and bacterial spot.",
        "Rotate crops and avoid wetting leaves.",
        "Irregular watering and overcrowding.",
        "Tomatoes belong to the nightshade family."
    ),

    "Potato": plant(
        "Solanum tuberosum", "Solanaceae", "Tuber crop",
        "South America",
        "A vegetable crop grown for its underground tubers.",
        "Full sunlight.",
        "Keep soil evenly moist during growth.",
        "Loose, well-draining soil.", "15–25°C",
        "Moderate humidity.", "Balanced vegetable fertilizer.",
        "Add soil around the base as plants grow.",
        "Seed potatoes.",
        "Produces small white or purple flowers.",
        "Aphids and potato beetles.",
        "Early blight and late blight.",
        "Use healthy planting material and rotate crops.",
        "Waterlogging and poorly drained soil.",
        "The edible part is an underground stem tuber."
    ),

    "Chilli": plant(
        "Capsicum annuum", "Solanaceae",
        "Fruit-bearing vegetable", "Central and South America",
        "A warm-weather plant that produces spicy fruits.",
        "6 hours or more of sunlight.",
        "Water when the upper soil starts drying.",
        "Well-draining fertile soil.", "20–32°C",
        "Moderate humidity.",
        "Balanced vegetable fertilizer.",
        "Remove damaged leaves and support heavy branches.",
        "Seeds.", "Small white flowers.",
        "Aphids, thrips and mites.",
        "Leaf curl and bacterial leaf spot.",
        "Control pests and avoid waterlogging.",
        "Excessive watering.",
        "Chillies come in many shapes, colours and heat levels."
    ),

    "Brinjal": plant(
        "Solanum melongena", "Solanaceae",
        "Fruit-bearing vegetable", "South Asia",
        "A warm-season vegetable with purple, green or white fruits.",
        "Full sunlight.",
        "Water regularly without waterlogging.",
        "Fertile, well-draining soil.", "22–32°C",
        "Moderate humidity.",
        "Compost and balanced fertilizer.",
        "Support branches carrying heavy fruits.",
        "Seeds.", "Purple or white flowers.",
        "Shoot borers and aphids.",
        "Bacterial wilt and leaf spots.",
        "Crop rotation and healthy seedlings.",
        "Growing in shade.",
        "Brinjal is also called eggplant or aubergine."
    ),

    "Mango": plant(
        "Mangifera indica", "Anacardiaceae", "Fruit tree",
        "South Asia",
        "A tropical tree grown for its sweet fruits.",
        "Full sunlight.",
        "Water young trees regularly; mature trees need less frequent watering.",
        "Deep, well-draining soil.", "20–35°C",
        "Tropical humidity.",
        "Compost and suitable fruit-tree fertilizer.",
        "Prune damaged branches.",
        "Grafting or seeds.",
        "Produces clusters of small flowers.",
        "Fruit flies and mealybugs.",
        "Anthracnose and powdery mildew.",
        "Maintain airflow and remove infected plant material.",
        "Waterlogging.",
        "India has many well-known mango varieties."
    ),

    "Banana": plant(
        "Musa species", "Musaceae", "Large herbaceous plant",
        "Southeast Asia",
        "A tropical plant with large leaves and edible fruits.",
        "Bright sunlight.",
        "Water regularly; keep soil moist but not soggy.",
        "Rich, well-draining soil.", "22–32°C",
        "High humidity.",
        "Compost and potassium-rich fertilizer.",
        "Remove old leaves and manage extra shoots.",
        "Suckers or tissue culture.",
        "Produces a large hanging flower cluster.",
        "Aphids and weevils.",
        "Panama disease and leaf spots.",
        "Use healthy planting material.",
        "Allowing soil to become waterlogged.",
        "Banana plants are not true woody trees."
    ),

    "Papaya": plant(
        "Carica papaya", "Caricaceae", "Fruit-bearing plant",
        "Central America",
        "A tropical plant that grows quickly and produces papaya fruits.",
        "Full sunlight.",
        "Water regularly while ensuring drainage.",
        "Fertile, well-draining soil.", "22–32°C",
        "Warm, moderate to high humidity.",
        "Compost and balanced fertilizer.",
        "Remove dead leaves.", "Seeds.",
        "Small flowers on the trunk or branches.",
        "Aphids and mites.",
        "Papaya ringspot virus and root rot.",
        "Control insect vectors and use healthy seeds.",
        "Poor drainage.",
        "Papaya plants can grow fruits relatively quickly."
    ),

    "Lemon": plant(
        "Citrus limon", "Rutaceae", "Fruit tree",
        "Asia",
        "A citrus plant grown for its sour, aromatic fruits.",
        "At least 6 hours of sunlight.",
        "Water when upper soil begins drying.",
        "Well-draining slightly acidic soil.", "18–32°C",
        "Moderate humidity.",
        "Citrus-specific fertilizer.",
        "Prune dead branches and maintain airflow.",
        "Seeds, grafting or cuttings.",
        "Produces fragrant white flowers.",
        "Citrus leaf miners, aphids and scale insects.",
        "Citrus canker and root rot.",
        "Maintain airflow and avoid wet foliage for long periods.",
        "Poor drainage and insufficient sunlight.",
        "Lemon trees can flower and fruit more than once a year."
    )
}


# =========================================================
# SESSION STATE
# =========================================================

if "selected_plant" not in st.session_state:
    st.session_state.selected_plant = None

if "history" not in st.session_state:
    try:
        st.session_state.history = (
            json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
            if HISTORY_FILE.exists() else []
        )
    except Exception:
        st.session_state.history = []

if "language" not in st.session_state:
    st.session_state.language = "English"

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# =========================================================
# MODEL LOADING
# =========================================================
# =========================================================
# MODEL LOADING - EXPANDED 38 CATEGORY MODEL
# =========================================================
# =========================================================
# MODEL LOADING - EXPANDED 38 CATEGORY MODEL
# =========================================================

NEW_MODEL_PATH = (
    BASE_DIR / "model" / "model" / "plant_sense_model_38.keras"
)

CLASS_FILE_PATH = (
    BASE_DIR / "model" / "model" / "plant_sense_classes_38.json"
)


@st.cache_resource
def load_plant_model():

    if not NEW_MODEL_PATH.exists():
        raise FileNotFoundError(
            f"New model not found: {NEW_MODEL_PATH}"
        )

    if not CLASS_FILE_PATH.exists():
        raise FileNotFoundError(
            f"Class mapping not found: {CLASS_FILE_PATH}"
        )

    with open(CLASS_FILE_PATH, "r", encoding="utf-8") as file:
        classes = json.load(file)

    loaded_model = tf.keras.models.load_model(
        str(NEW_MODEL_PATH),
        compile=False
    )

    if loaded_model.output_shape[-1] != len(classes):
        raise ValueError(
            "Model output count does not match class mapping."
        )

    return loaded_model, classes


try:
    model, CLASS_NAMES = load_plant_model()
    st.sidebar.success("🌿 38-category AI model loaded")

except Exception as error:
    model = None
    CLASS_NAMES = []
    st.sidebar.error("AI model could not be loaded.")
    st.sidebar.caption(str(error))


def readable_prediction(class_name):

    parts = class_name.split("___")

    if len(parts) != 2:
        return "Unknown", "Unknown", "Unrecognised category."

    crop_name = parts[0]
    disease_name = parts[1]

    crop_name = " ".join(
        crop_name.replace("_", " ").replace(",", "").split()
    )

    crop_aliases = {
        "Pepper bell": "Bell Pepper",
        "Corn (maize)": "Corn",
        "Cherry (including sour)": "Cherry"
    }

    crop_name = crop_aliases.get(crop_name, crop_name)

    if disease_name.lower() == "healthy":
        return (
            crop_name,
            "Healthy",
            "The model identified this image as belonging to the healthy category."
        )

    disease_name = " ".join(disease_name.replace("_", " ").split())

    explanation = (
        "The model identified a possible "
        + disease_name
        + " pattern. This result should be checked against "
        "the plant's visible symptoms and growing conditions."
    )

    return crop_name, disease_name, explanation


# =========================================================
# SAVE PLANT SCAN HISTORY
# =========================================================

def save_history(record):

    st.session_state.history.insert(0, record)

    st.session_state.history = st.session_state.history[:100]

    try:
        HISTORY_FILE.write_text(
            json.dumps(
                st.session_state.history,
                indent=4
            ),
            encoding="utf-8"
        )

    except Exception:
        pass


# =========================================================
# WELCOME SCREEN
# =========================================================

# =========================================================
# WELCOME SCREEN - BOTANICAL GREENHOUSE
# =========================================================

if "welcome_started" not in st.session_state:
    st.session_state.welcome_started = False

if not st.session_state.welcome_started:

    st.html("""
    <style>
    .greenhouse {
        position: relative;
        min-height: 620px;
        overflow: hidden;
        border-radius: 25px;
        background:
            radial-gradient(ellipse at 50% 5%, #fff7d9 0%, transparent 45%),
            linear-gradient(180deg, #b8d8b5 0%, #e5edce 48%, #8eae78 100%);
        border: 5px solid #315d40;
        box-shadow: 0 15px 40px rgba(25,65,40,.2);
        display: flex;
        justify-content: center;
        align-items: center;
    }

    .glass-roof {
        position: absolute;
        inset: 0 0 auto 0;
        height: 48%;
        background:
            repeating-linear-gradient(90deg,
                transparent 0 95px,
                rgba(35,75,49,.65) 96px 101px),
            repeating-linear-gradient(0deg,
                transparent 0 65px,
                rgba(35,75,49,.5) 66px 71px);
        border-bottom: 7px solid #315d40;
        clip-path: polygon(0 0,100% 0,100% 65%,50% 100%,0 65%);
        opacity: .8;
    }

    .sunlight {
        position: absolute;
        width: 420px;
        height: 420px;
        border-radius: 50%;
        background: radial-gradient(circle,
            rgba(255,255,220,.8), transparent 70%);
        top: -170px;
        left: calc(50% - 210px);
    }

    .garden-floor {
        position: absolute;
        bottom: 0;
        width: 100%;
        height: 28%;
        background: linear-gradient(180deg,#819c65,#365d3c);
        clip-path: polygon(0 0,100% 0,100% 100%,0 100%);
    }

    .garden-path {
        position: absolute;
        bottom: 0;
        left: 35%;
        width: 30%;
        height: 28%;
        background: linear-gradient(180deg,#d9d0ae,#a99b76);
        clip-path: polygon(40% 0,60% 0,100% 100%,0 100%);
    }

    .plant-decoration {
        position: absolute;
        bottom: 12%;
        font-size: clamp(55px, 8vw, 105px);
        filter: drop-shadow(0 5px 5px rgba(0,0,0,.2));
        z-index: 2;
    }

    .plant-left { left: 3%; }
    .plant-right { right: 3%; }

    .greenhouse-door {
        position: absolute;
        top: 12%;
        bottom: 8%;
        width: 15%;
        z-index: 4;
        border: 7px solid #315d40;
        background: linear-gradient(135deg,
            rgba(224,248,221,.65),
            rgba(116,166,126,.25));
        box-shadow: inset 0 0 20px rgba(255,255,255,.5);
    }

    .greenhouse-door.left {
        left: 0;
        transform-origin: left;
        animation: doorLeft 1.5s ease-in-out .4s both;
    }

    .greenhouse-door.right {
        right: 0;
        transform-origin: right;
        animation: doorRight 1.5s ease-in-out .4s both;
    }

    .greenhouse-door::before {
        content: "";
        position: absolute;
        inset: 10px;
        border: 3px solid rgba(49,93,64,.65);
    }

    .greenhouse-door::after {
        content: "";
        position: absolute;
        top: 45%;
        right: 12px;
        width: 7px;
        height: 48px;
        border-radius: 5px;
        background: #315d40;
    }

    @keyframes doorLeft {
        from { transform: perspective(800px) rotateY(0deg); }
        to { transform: perspective(800px) rotateY(-75deg); }
    }

    @keyframes doorRight {
        from { transform: perspective(800px) rotateY(0deg); }
        to { transform: perspective(800px) rotateY(75deg); }
    }

    .welcome-content {
        position: relative;
        z-index: 5;
        max-width: 650px;
        margin: 30px;
        padding: 35px 25px;
        text-align: center;
        border: 1px solid rgba(255,255,255,.7);
        border-radius: 25px;
        background: rgba(250,249,232,.78);
        backdrop-filter: blur(9px);
        box-shadow: 0 12px 35px rgba(25,65,40,.15);
        animation: contentReveal 1.2s ease 1.1s both;
    }

    .welcome-content h1 {
        font-family: 'Playfair Display', serif;
        color: #17452d;
        font-size: clamp(30px, 5vw, 52px);
        margin-bottom: 12px;
    }

    .welcome-content p {
        color: #315b3c;
        font-size: clamp(14px, 2vw, 18px);
        line-height: 1.7;
    }

    .welcome-leaf {
        font-size: 48px;
        margin-bottom: 5px;
    }

    @keyframes contentReveal {
        from { opacity: 0; transform: translateY(18px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @media (max-width: 600px) {
        .greenhouse {
            min-height: 570px;
        }
        .welcome-content {
            margin: 15px;
            padding: 25px 14px;
        }
        .greenhouse-door {
            width: 10%;
        }
        .plant-decoration {
            font-size: 50px;
        }
    }

    @media (prefers-reduced-motion: reduce) {
        .greenhouse-door, .welcome-content {
            animation: none !important;
        }
    }
    </style>

    <div class="greenhouse">
        <div class="glass-roof"></div>
        <div class="sunlight"></div>

        <div class="garden-floor"></div>
        <div class="garden-path"></div>

        <div class="plant-decoration plant-left">🪴🌿</div>
        <div class="plant-decoration plant-right">🌿🪴</div>

        <div class="greenhouse-door left"></div>
        <div class="greenhouse-door right"></div>

        <div class="welcome-content">
            <div class="welcome-leaf">🌿</div>
            <h1>Welcome to Your Green World</h1>
            <p>
                Discover plants, understand their health
                and grow a greener tomorrow.
            </p>
            <div style="font-size:30px; margin-top:15px;">
                🌱 &nbsp; 🍃 &nbsp; 🌼
            </div>
        </div>
    </div>
    """)

    st.write("")

    _, center, _ = st.columns([1, 2, 1])

    with center:
        if st.button("🌿 Start Exploring", use_container_width=True):
            st.session_state.welcome_started = True
            st.rerun()

    st.stop()
# LOGIN SYSTEM
# DEMO LOGIN SYSTEM
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

DEMO_EMAIL = "plantsense@gmail.com"
DEMO_PASSWORD = "Plant@123"

if not st.session_state.logged_in:

    st.title("🌿 Plant Sense AI")
    st.subheader("Welcome!")

    st.info("Use the demo credentials below to explore the application.")

    st.write("**Demo Email:** plantsense@gmail.com")
    st.write("**Demo Password:** Plant@123")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login", use_container_width=True):
        if email.strip().lower() == DEMO_EMAIL and password == DEMO_PASSWORD:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Incorrect email or password.")

    st.stop()
def go_to_page(page_name):
    st.session_state.selected_page = page_name




# =========================================================
# SIDEBAR AND NAVIGATION
# =========================================================

with st.sidebar:
    st.markdown("## 🌿 Plant Sense AI")
    st.caption(T("tagline"))

    st.selectbox(
        T("language"),
        ["English", "Hindi", "Kannada"],
        key="language"
    )
    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.rerun()

    pages = [
        T("home"),
        T("scanner"),
        T("greenpedia"),
        T("journey"),
        T("assistant")
    ]

    selected = st.radio(
        T("menu"),
        pages,
        index=st.session_state.get("dashboard_page", 0)
    )
page_index = pages.index(selected)

PAGE_KEYS = [
    "Home",
    "AI Plant Scanner",
    "Greenpedia",
    "Plant Journey",
    "Plant Care Assistant"
]

page = PAGE_KEYS[page_index]

with st.sidebar:
    st.divider()
    st.markdown("🌱 Growing a greener tomorrow")
    st.caption("Plant Sense AI")

# =========================================================
# HOME
# =========================================================

if page == "Home":

    st.markdown(
        f"""
        <div class="hero">
            <h1>🌿 {T("welcome")}</h1>
            <p>{T("welcome_text")}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.title(T("journey_title"))

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="section-card">
                <h3>🔍 {T("scanner")}</h3>
                <p>{T("scanner_desc")}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(
            T("scanner"),
            key="dashboard_scanner",
            use_container_width=True
        ):
            st.session_state["dashboard_page"] = 1
            st.rerun()

    with col2:
        st.markdown(
            f"""
            <div class="section-card">
                <h3>🌱 {T("greenpedia")}</h3>
                <p>{T("green_desc")}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(
            T("greenpedia"),
            key="dashboard_greenpedia",
            use_container_width=True
        ):
            st.session_state["dashboard_page"] = 2
            st.rerun()

    with col3:
        st.markdown(
            f"""
            <div class="section-card">
                <h3>💚 {T("assistant")}</h3>
                <p>{T("care_desc")}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button(
            T("assistant"),
            key="dashboard_assistant",
            use_container_width=True
        ):
            st.session_state["dashboard_page"] = 4
            st.rerun()

    st.divider()

    st.subheader(T("knowledge"))
    st.write(T("knowledge_text"))




# =========================================================
# GREENPEDIA
# =========================================================

elif page == "Greenpedia":

    st.title("🌱 " + T("greenpedia"))

    st.write(
        localize(
            "Welcome to your plant encyclopedia. Search for a plant "
            "and read its complete profile and care information."
        )
    )

    if st.session_state.selected_plant not in PLANTS:
        st.session_state.selected_plant = None

    if st.session_state.selected_plant is None:

        search = st.text_input(
            "🔍 " + T("search"),
            placeholder=T("search_hint")
        )

        filtered = [
            name for name in PLANTS
            if search.lower() in name.lower()
            or search.lower() in localize(name).lower()
        ]

        st.caption(
            f"{len(filtered)} {T('plants_available')}"
        )

        if filtered:
            cols = st.columns(3)

            for i, name in enumerate(filtered):

                details = PLANTS[name]

                with cols[i % 3]:
                    st.markdown(
                        f"""
                        <div class="section-card">
                            <h3>🌿 {localize(name)}</h3>
                            <p>{localize(details['type'])}</p>
                            <p>{localize(details['description'])}</p>
                            <p class="small-note">
                                {localize('Scientific name')}: {details['scientific']}
                            </p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    if st.button(
                        T("explore") + " " + localize(name),
                        key="explore_" + name,
                        use_container_width=True
                    ):
                        st.session_state.selected_plant = name
                        st.rerun()

        else:
            st.warning(T("no_plant"))

    else:

        name = st.session_state.selected_plant
        details = PLANTS[name]

        if st.button(T("back")):
            st.session_state.selected_plant = None
            st.rerun()

        st.divider()

        st.title("🌿 " + localize(name))

        st.caption(
            localize("Scientific name") + ": " + details["scientific"]
        )


        st.markdown(f"## 📖 {T('about')}")
        st.write(localize(details["description"]))

        st.divider()

        st.markdown("### 🌱 Plant identity")
        st.write(f"**{T('family')}:** {details['family']}")
        st.write(f"**{T('type')}:** {localize(details['type'])}")
        st.write(f"**{T('origin')}:** {localize(details['origin'])}")

        st.divider()

        st.markdown("### ☀️ Growing conditions")
        st.write(f"**{T('sunlight')}:** {localize(details['sunlight'])}")
        st.write(f"**{T('watering')}:** {localize(details['watering'])}")
        st.write(f"**{T('soil')}:** {localize(details['soil'])}")
        st.write(f"**{T('temperature')}:** {localize(details['temperature'])}")
        st.write(f"**{T('humidity')}:** {localize(details['humidity'])}")

        st.divider()

        st.markdown("### 🌿 Care and maintenance")
        st.write(f"**{T('fertilizer')}:** {localize(details['fertilizer'])}")
        st.write(f"**{T('maintenance')}:** {localize(details['maintenance'])}")
        st.write(f"**{T('propagation')}:** {localize(details['propagation'])}")
        st.write(f"**{T('flowering')}:** {localize(details['flowering'])}")

        st.divider()

        st.markdown("### 🛡️ Plant health")
        st.write(f"**{T('pests')}:** {localize(details['pests'])}")
        st.write(f"**{T('diseases')}:** {localize(details['diseases'])}")
        st.write(f"**{T('prevention')}:** {localize(details['prevention'])}")
        st.write(f"**{T('mistakes')}:** {localize(details['mistakes'])}")

        st.divider()

        st.markdown("### ✨ Did you know?")
        st.write(localize(details["facts"]))




        st.caption(T("variation"))
# =========================================================
# AI PLANT SCANNER
# =========================================================

elif page == "AI Plant Scanner":

    st.title("🔍 " + T("scanner"))
    st.write(T("scanner_intro"))
    st.warning(T("supported"))

    uploaded = st.file_uploader(
        T("upload"),
        type=["jpg", "jpeg", "png"]
    )

    if uploaded:

        image = Image.open(uploaded).convert("RGB")

        st.image(
            image,
            caption=localize("Uploaded plant image"),
            use_container_width=True
        )

        if st.button(T("analyse"), use_container_width=True):

            if model is None:
                st.error(T("model_missing"))

            else:
                try:
                    prepared = image.resize((160, 160))

                    array = np.array(
                        prepared,
                        dtype=np.float32
                    )

                    array = np.expand_dims(array, axis=0)

                    prediction = model.predict(array, verbose=0)
                    prediction = np.array(prediction).flatten()

                    if len(prediction) != len(CLASS_NAMES):
                        st.error(T("no_model_match"))

                    else:
                        index = int(np.argmax(prediction))
                        confidence = float(prediction[index]) * 100

                        crop, disease, explanation = readable_prediction(
                            CLASS_NAMES[index]
                        )

                        crop = localize(crop)
                        disease = (
                            T("healthy")
                            if disease == "Healthy"
                            else localize(disease)
                        )
                        explanation = localize(explanation)

                        st.divider()
                        st.success(T("analysis_done"))
                        st.subheader("🌱 " + T("results"))

                        st.write(f"**{T('plant')}:** {crop}")
                        st.write(f"**{T('prediction')}:** {disease}")
                        st.write(
                            f"**{T('score')}:** {confidence:.2f}%"
                        )
                        st.write(explanation)

                        st.info(T("disclaimer"))

                        record = {
                            "plant": crop,
                            "result": disease,
                            "confidence": round(confidence, 2),
                            "date": datetime.now().strftime(
                                "%d %b %Y, %I:%M %p"
                            )
                        }

                        save_history(record)
                        st.session_state.last_result = record

                        st.subheader("🌿 " + T("recommendations"))
                        st.write(T("recommendation_text"))

                except Exception as error:
                    st.error(T("error"))
                    st.code(str(error))


# =========================================================
# PLANT JOURNEY
# =========================================================

elif page == "Plant Journey":

    st.title("📖 " + T("journey"))
    st.write(T("journey_intro"))

    if st.session_state.history:

        st.success(
            f"{len(st.session_state.history)} {T('saved')}"
        )

        for index, record in enumerate(st.session_state.history):

            plant_name = record.get("plant", T("unknown"))
            date = record.get("date", T("unknown"))

            st.markdown(
                f"""
                <div class="section-card">
                    <h3>🌿 {plant_name}</h3>
                    <p>{T('date')}: {date}</p>
                    <p>{T('result')}: {record.get('result', T('unknown'))}</p>
                    <p>{T('score')}: {record.get('confidence', 'N/A')}%</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        if st.button(T("clear")):
            st.session_state.history = []

            try:
                if HISTORY_FILE.exists():
                    HISTORY_FILE.unlink()
            except Exception:
                pass

            st.rerun()

    else:
        st.info(T("empty_history"))


# =========================================================
# PLANT CARE ASSISTANT
# =========================================================

# =========================================================
# PLANT CARE ASSISTANT
# =========================================================

elif page == "Plant Care Assistant":

    st.title("💚 " + T("assistant"))
    st.write(T("assistant_intro"))

    selected_plant = st.selectbox(
        T("choose"),
        list(PLANTS.keys()),
        format_func=lambda x: localize(x)
    )

    details = PLANTS[selected_plant]

    st.markdown(
        f"""
        <div class="section-card">
            <h2>🌿 {localize(selected_plant)}</h2>
            <p>{localize(details['description'])}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.subheader("💬 Ask Your Plant Care Question")

    question = st.text_input(
        "What would you like to know about this plant?",
        placeholder="Example: Why are my plant's leaves turning yellow?"
    )

    if st.button("Ask Assistant", use_container_width=True):

        if not question.strip():
            st.warning("Please type a question first.")

        else:
            q = question.lower().strip()

            st.markdown("### 🌿 Plant Care Assistant's Answer")

            # Watering
            if any(word in q for word in [
                "water", "watering", "thirst", "dry soil",
                "wet soil", "overwater", "underwater",
                "how often", "how much water"
            ]):
                st.write("💧 " + localize(details["watering"]))
                st.write(
                    "Check the soil before watering and ensure "
                    "that excess water can drain."
                )

            # Sunlight
            elif any(word in q for word in [
                "sun", "light", "sunlight", "bright", "dark",
                "shade"
            ]):
                st.write("☀️ " + localize(details["sunlight"]))

            # Soil and pot
            elif any(word in q for word in [
                "soil", "pot", "mud", "repot", "drainage"
            ]):
                st.write("🌱 " + localize(details["soil"]))

            # Temperature
            elif any(word in q for word in [
                "temperature", "heat", "cold", "hot", "weather"
            ]):
                st.write("🌡️ " + localize(details["temperature"]))

            # Fertilizer
            elif any(word in q for word in [
                "fertilizer", "food", "nutrient",
                "compost", "feed", "manure"
            ]):
                st.write("🌿 " + localize(details["fertilizer"]))

            # Yellow or brown leaves and maintenance
            elif any(word in q for word in [
                "yellow", "brown", "leaf", "leaves",
                "prune", "cut", "maintenance",
                "drooping", "wilting", "falling"
            ]):
                st.write("🍃 " + localize(details["maintenance"]))
                st.write("Watering guidance: " + localize(details["watering"]))
                st.write("Sunlight guidance: " + localize(details["sunlight"]))
                st.info(
                    "Leaf changes can have different causes. "
                    "Check watering, sunlight and growing conditions "
                    "before deciding what is wrong."
                )

            # Pests
            elif any(word in q for word in [
                "pest", "insect", "bug", "mealybug",
                "spider mite", "aphid", "whitefly"
            ]):
                st.write("🐛 " + localize(details["pests"]))

            # Diseases
            elif any(word in q for word in [
                "disease", "prevent", "protect", "rot",
                "infection", "fungus", "fungal", "sick"
            ]):
                st.write("🛡️ " + localize(details["prevention"]))
                st.write(
                    "Common diseases: " + localize(details["diseases"])
                )

            # Propagation
            elif any(word in q for word in [
                "grow", "propagate", "multiply",
                "cutting", "reproduce", "new plant"
            ]):
                st.write("🌱 " + localize(details["propagation"]))

            # General care
            elif any(word in q for word in [
                "care", "look after", "healthy",
                "maintain", "help", "dying", "problem"
            ]):
                st.write("🌿 " + localize(details["description"]))
                st.write("Watering: " + localize(details["watering"]))
                st.write("Sunlight: " + localize(details["sunlight"]))
                st.write("Soil: " + localize(details["soil"]))
                st.write("Temperature: " + localize(details["temperature"]))

            else:
                st.info(
                    "I don't have a specific answer for that question yet. "
                    "Try asking about watering, sunlight, soil, temperature, "
                    "fertilizer, yellow leaves, pests, diseases or propagation."
                )

    st.divider()
    st.subheader("🌱 Complete Care Guide")

    care_fields = [
        ("sunlight", "sunlight"),
        ("watering", "watering"),
        ("soil", "soil"),
        ("temperature", "temperature"),
        ("fertilizer", "fertilizer"),
        ("maintenance", "maintenance"),
        ("pests", "pests"),
        ("prevention", "prevention")
    ]

    for label, field in care_fields:
        st.subheader(T(label))
        st.write(localize(details[field]))

    st.info(T("variation"))







# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown(
    f"""
    <div style="text-align:center; padding:15px; color:#52745d;">
        <h3>🌿 Plant Sense AI</h3>
        <p>{T('green_footer')}</p>
        <p>{T('footer_words')}</p>
    </div>
    """,
    unsafe_allow_html=True
)
