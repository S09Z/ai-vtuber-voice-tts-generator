# 🎙️ AI VTuber Voice Generator (Thai → Vtuber Accent)

## 🎯 Project Goal

Build an **offline TTS system** that:

* Accepts **Thai text**
* Outputs **Thai speech with cute Vtuber-style accent**
* Runs locally (Mac / Windows, CPU → GPU scalable)
* Prioritizes **naturalness + style over linguistic perfection**

---

## 🧠 Core Strategy (IMPORTANT)

⚠️ Do NOT train model first.

Use pipeline:

Thai Text
→ (Thai G2P → Romanized phoneme)
→ (BERT-VITS2 TTS)
→ (RVC Voice Conversion)
→ Final Vtuber Voice

---

## 🏗️ System Architecture

### 1. Text Processing

* Thai → phoneme (Romanization)
* Start simple (rule-based)
* Future: PyThaiNLP / IPA

### 2. TTS Engine

* Model: Hololive-Style-BERT-VITS2
* Input: phoneme (NOT Thai raw text)
* Output: clean neutral speech

### 3. Voice Conversion

* Model: RVC (Retrieval-based Voice Conversion)
* Purpose: apply Vtuber identity (tone, cuteness, emotion)

---

## 📦 Tech Stack

### Core

* Python 3.10
* PyTorch
* UV (package manager)

### TTS

* BERT-VITS2 (Hololive-style)

### Voice Conversion

* RVC

### Audio

* librosa
* soundfile

---

## 📁 Project Structure

tts-vtuber/
├── g2p/
│   └── thai_to_romaji.py
├── tts/
│   └── bert_vits2_wrapper.py
├── rvc/
│   └── rvc_wrapper.py
├── pipeline/
│   └── run.py
├── outputs/
│   └── output.wav
└── configs/
└── config.yaml

---

## 🔁 Pipeline Flow

```python
text = "สวัสดีค่ะ"

phoneme = thai_to_romaji(text)

wav_tts = tts.generate(phoneme)

wav_final = rvc.convert(wav_tts)

save(wav_final)
```

---

## ⚙️ Default Parameters

### BERT-VITS2

* noise_scale: 0.6
* length_scale: 0.9
* speaker: vtuber / female

### RVC

* f0_method: rmvpe
* pitch: +3
* index_rate: 0.75
* protect: 0.3

---

## 🚀 MVP Development Plan

### Phase 1 (NOW)

* [ ] Run pretrained BERT-VITS2
* [ ] Implement simple Thai → romaji
* [ ] Connect TTS → RVC
* [ ] Generate first audio

### Phase 2

* [ ] Improve phoneme accuracy
* [ ] Add better RVC model
* [ ] Tune pitch + prosody

### Phase 3

* [ ] Fine-tune TTS on vtuber dataset
* [ ] Multi-speaker support
* [ ] Real-time inference

---

## 🧠 Key Engineering Principles

### 1. Sound First

If audio is not generated → nothing else matters.

### 2. Keep It Simple

Avoid over-engineering early.

### 3. Style > Language Accuracy

Focus on:

* tone
* cuteness
* personality

---

## ⚠️ Common Pitfalls

❌ Feeding Thai text directly to TTS
❌ Training model too early
❌ Using low-quality RVC model
❌ Ignoring pitch tuning

---

## 🔥 Success Criteria (MVP)

* Input: "สวัสดีค่ะ"
* Output: understandable + cute vtuber voice
* Runs fully offline
* No crashes

---

## 🧩 Future Enhancements

* Thai IPA phoneme system
* Emotion embedding
* Style tokens (happy / shy / energetic)
* Real-time streaming TTS
