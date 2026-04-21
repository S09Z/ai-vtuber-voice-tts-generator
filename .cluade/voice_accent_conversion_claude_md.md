# Claude.md — Thai → Japanese Accent Cute VTuber TTS

## 1. Project Overview

This project builds a **high-quality offline Text-to-Speech (TTS) system** that:
- Takes **Thai text input**
- Outputs **Japanese-accented speech**
- Uses a **cute anime / VTuber-style voice**

Key characteristics:
- Offline generation (quality > latency)
- Strong **style control (kawaii / soft / expressive)**
- Designed for **future GPU scaling (RTX 5070)**
- Initially runnable on **Mac M3 (CPU / MPS)**

---

## 2. Core Idea (Important)

This is NOT just TTS.

You are solving **3 problems simultaneously**:
1. Text → phoneme (Thai linguistic system)
2. Phoneme → "Japanese-like pronunciation"
3. Audio generation with **anime-style prosody**

---

## 3. System Architecture (Recommended)

### Final Pipeline (Target)

```
Thai Text
   ↓
G2P (Thai → Phoneme)
   ↓
Accent Converter (Thai phoneme → Japanese-style phoneme)
   ↓
TTS Model (Style-conditioned)
   ↓
Waveform Output (Cute VTuber voice)
```

---

## 4. Model Strategy

### Phase 1 (MVP - Fastest path)
Use:
- **VITS (multi-speaker)** OR
- **StyleTTS2 (preferred for style control)**

Why:
- End-to-end
- Supports expressive speech
- Easier to control "cute" style

---

### Phase 2 (High Quality)

Upgrade to:
- StyleTTS2 + Reference Encoder
- Diffusion-based TTS (optional)

Add:
- Style embedding
- Prosody conditioning

---

## 5. Key Components

### 5.1 Thai G2P (Critical)

Convert Thai text → phoneme

Options:
- PyThaiNLP
- Custom rule-based + dictionary

Output example:
```
"สวัสดี" → sa-wat-dee
```

---

### 5.2 Accent Conversion Layer (CORE INNOVATION)

Convert Thai phoneme → Japanese-style pronunciation

Example:
```
Thai: sa-wat-dee
JP-style: sa-wa-ti (soft ending, clipped tone)
```

Techniques:
- Rule-based mapping (start here)
- IPA-based transformation (better)
- Learned mapping (advanced)

---

### 5.3 Style Control (VTuber Voice)

To achieve "cute anime voice":

Manipulate:
- Pitch (F0 ↑ higher)
- Speaking rate (slightly faster)
- Energy (soft but lively)
- Intonation (bouncy pattern)

Implementation:
- Style embedding
- Reference audio encoder
- Manual F0 scaling (baseline)

---

## 6. Data Strategy

### 6.1 Minimum Dataset (MVP)

- 1 female speaker
- 5–10 hours clean audio
- High pitch / soft tone preferred

---

### 6.2 Ideal Dataset

- Japanese female voice dataset (anime-like)
- Expressive speech dataset
- Optional: fine-tune with VTuber clips (cleaned)

---

### 6.3 Data Format

```
/audio/*.wav
/metadata.csv

Format:
filename|text
```

---

## 7. Training Setup

### Local (Mac M3)
- Use for:
  - preprocessing
  - small experiments

### GPU (Future RTX 5070)
- Full training
- Batch size scaling
- Mixed precision (fp16)

---

## 8. Inference Design

Offline generation:

```
input.txt → preprocess → synthesize → output.wav
```

Optional features:
- Style slider (cute ↔ neutral)
- Pitch control
- Speed control

---

## 9. MVP Roadmap (Practical)

### Step 1
- Train basic TTS (Thai or JP dataset)

### Step 2
- Add Thai G2P

### Step 3
- Implement phoneme accent mapping (rule-based)

### Step 4
- Add style control (pitch + speed)

### Step 5
- Fine-tune for VTuber voice

---

## 10. Risks (Reality Check)

- Thai → Japanese accent is **not natural mapping**
- "Cute voice" mostly comes from **prosody, not phoneme**
- Data quality > model choice
- Overfitting happens easily with small dataset

---

## 11. Future Extensions

- Real-time VTuber system
- Voice cloning
- Emotion control (happy / shy / energetic)
- Multi-character system

---

## 12. Open Questions

- Will you train your own voice or use dataset?
- How important is identity consistency?
- Do you want controllable emotion presets?

---

## 13. Repo Structure (Suggested)

```
project/
 ├── data/
 ├── g2p/
 ├── accent/
 ├── tts/
 ├── inference/
 ├── configs/
 └── scripts/
```

---

## 14. Guiding Principle

> "Accent is phoneme behavior. Cuteness is prosody."

Do not mix them.

Build them as separate modules.

