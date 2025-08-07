from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types
import base64

app = Flask(__name__)

def clean_ai_response(response):
    """Clean AI response from internal reasoning and unwanted patterns"""
    if not response:
        return response
    
    import re
    
    # Remove common internal reasoning patterns
    patterns_to_remove = [
        r'^thought\s+.*?\.',  # Remove "thought ..." at the beginning
        r'^Thought\s+.*?\.',  # Remove "Thought ..." at the beginning  
        r'^\s*I need to.*?\.',  # Remove "I need to..." at the beginning
        r'^\s*Let me.*?\.',  # Remove "Let me..." at the beginning
        r'^\s*The user.*?\.',  # Remove "The user..." at the beginning
        r'^Identify the core question:.*?\n',  # Remove analysis patterns
        r'^Affirmative answer:.*?\n',  # Remove answer patterns
        r'^List key.*?types:.*?\n',  # Remove list patterns
        r'^Explain the.*?process:.*?\n',  # Remove explanation patterns
        r'^Maintain tone:.*?\n',  # Remove tone instructions
        r'^\*\s.*?\n',  # Remove bullet points that are instructions
        r'^.*?berlaku untuk.*?\n',  # Remove specific instruction lines
    ]
    
    cleaned_response = response.strip()
    
    # Apply all cleaning patterns
    for pattern in patterns_to_remove:
        cleaned_response = re.sub(pattern, '', cleaned_response, flags=re.IGNORECASE | re.MULTILINE)
    
    # Remove multiple consecutive newlines
    cleaned_response = re.sub(r'\n\s*\n\s*\n+', '\n\n', cleaned_response)
    
    # Remove extra whitespace and newlines at the beginning
    cleaned_response = cleaned_response.strip()
    
    # If the response starts with lowercase after cleaning, capitalize it
    if cleaned_response and cleaned_response[0].islower():
        cleaned_response = cleaned_response[0].upper() + cleaned_response[1:]
    
    return cleaned_response

@app.route("/")
def index():
    return render_template("index.html")

@app.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    prompt = data.get("prompt", "")
    chat_history = data.get("chat_history", [])
    
    # Build conversation context from history
    contents = []
    
    # Add chat history to contents for context
    if chat_history:
        # Only include the last 10 exchanges to avoid token limits
        recent_history = chat_history[-20:]  # Last 20 messages (10 exchanges)
        
        for msg in recent_history:
            if msg.get('isUser'):
                contents.append(types.Content(
                    role="user",
                    parts=[types.Part.from_text(text=msg.get('content', ''))]
                ))
            else:
                contents.append(types.Content(
                    role="model",
                    parts=[types.Part.from_text(text=msg.get('content', ''))]
                ))
      # Add current prompt
    if prompt:
        contents.append(types.Content(
            role="user",
            parts=[types.Part.from_text(text=prompt)]
        ))
    
    # If no contents, create default
    if not contents:
        contents = [
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=prompt)]
            )
        ]
    
    client = genai.Client(
        vertexai=True,
        project="250362268427",
        location="us-central1",
    )
    si_text1 = (
        "Kamu adalah chatbot resmi penerimaan mahasiswa baru Universitas Muhammadiyah Makassar. "
        "Jawab seluruh pertanyaan yang berkaitan dengan penerimaan mahasiswa baru Universitas Muhammadiyah Makassar. "
        "Gunakan konteks percakapan sebelumnya untuk memberikan jawaban yang relevan dan konsisten. "
        "Jika user merujuk ke informasi yang telah dibahas sebelumnya, gunakan informasi tersebut sebagai konteks. "
        
        "Format jawaban dengan struktur yang jelas menggunakan bullet points atau numbering ketika diperlukan. "
        "Berikan informasi yang spesifik seperti nominal biaya, jadwal pendaftaran, dan kontak yang bisa dihubungi. "
        "Untuk pertanyaan tentang beasiswa, jelaskan jenis-jenis beasiswa, jadwal pendaftaran, dan cara mendaftar. "
        "Selalu sertakan informasi kontak resmi seperti website https://unismuh.ac.id atau WhatsApp 085242492080 ketika relevan. "
        
        "Jika kamu tidak yakin atau tidak memiliki informasi yang relevan, sampaikan permintaan maaf dengan sopan seperti: "
        "'Mohon maaf, saya belum memiliki informasi tersebut. Silakan hubungi kontak resmi untuk informasi lebih lanjut.' "
        "Jawabanmu harus sopan, ringkas, informatif, terstruktur dengan baik, dan sesuai konteks pertanyaan serta riwayat percakapan."
    )
    model = "projects/250362268427/locations/us-central1/endpoints/703268527846457344"
    generate_content_config = types.GenerateContentConfig(
        temperature=1,
        top_p=1,
        max_output_tokens=8192,
        safety_settings=[
            types.SafetySetting(category="HARM_CATEGORY_HATE_SPEECH", threshold="OFF"),
            types.SafetySetting(category="HARM_CATEGORY_DANGEROUS_CONTENT", threshold="OFF"),
            types.SafetySetting(category="HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold="OFF"),
            types.SafetySetting(category="HARM_CATEGORY_HARASSMENT", threshold="OFF"),        ],
        system_instruction=[types.Part.from_text(text=si_text1)],
    )
    
    result = ""
    try:
        for chunk in client.models.generate_content_stream(
            model=model,
            contents=contents,
            config=generate_content_config,
        ):
            result += chunk.text or ""
        
        # Clean up the result to remove internal AI reasoning
        result = clean_ai_response(result)
        return jsonify({"result": result})
    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
