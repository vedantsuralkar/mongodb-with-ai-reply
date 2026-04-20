from google import genai

client = genai.Client(api_key="AIzaSyCVeF4z6qCBocFXUQK_rVKSSa8ceQxSi_4")
model = genai.GenerativeModel("gemini-1.5-flash")

def get_ai_reply(user_doubt):
    try:
        response = model.generate_content(user_doubt)
        return response.text
    except Exception as e:
        print("Gemini Error:", e)
        return "Error getting AI response"