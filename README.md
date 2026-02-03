# AI Voice Detector

**Description:**  
A REST API and web interface to detect whether a voice sample is **AI-generated** or spoken by a real human. Supports Tamil, English, Hindi, Malayalam, and Telugu.  

**Features:**  
- Hybrid detection (wav2vec embeddings, acoustic artifacts, pitch stability, silence patterns)  
- Confidence scoring (0.0 - 1.0)  
- Explanation engine (why a voice is AI/Human)  
- Browser-friendly frontend for MP3 uploads  
- API-key protected  

**Endpoints:**  

1. **JSON Base64 API**  
   - `POST /api/voice-detection`  
   - Body: `{ "language": "English", "audioFormat": "mp3", "audioBase64": "..." }`  

2. **Browser Upload API**  
   - `POST /api/voice-upload`  
   - Form data: `language`, `audio` (MP3 file)  

**Frontend:**  
Open `index.html` in browser → select language → upload MP3 → get classification, confidence, and explanation.  

**Usage:**  
```bash
uvicorn app:app --reload
