from faster_whisper import WhisperModel
from learning_memory import save_learning

AUDIO_FILE = "6530240106363757809.mov"

print("Whisper modeli yükleniyor...")

model = WhisperModel(
    "tiny",
    device="cpu",
    compute_type="int8"
)

print("Ses yazıya çevriliyor...")

segments, info = model.transcribe(
    AUDIO_FILE,
    beam_size=1
)

text = " ".join(segment.text for segment in segments).strip()

if len(text) < 100:
    raise RuntimeError("Yeterli metin bulunamadı.")

with open("video_transcript.txt", "w", encoding="utf-8") as file:
    file.write(text)

video = {
    "id": "6530240106363757809",
    "title": "Rusça Trading Eğitimi",
    "channel": "Kullanıcı tarafından yüklenen video"
}

save_learning(video, text)

print("Transkripsiyon tamamlandı!")
print("Metin öğrenme belleğine kaydedildi!")
print(text)