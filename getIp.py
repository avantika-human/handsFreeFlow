import speech_recognition as sr
from faster_whisper import WhisperModel

model = WhisperModel("base", compute_type= "int8")

def get_Ip():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.energy_threshold = 300
        r.pause_threshold = 2
        r.phrase_threshold = 1
        print("Listening.....")
        audio = r.listen(source)

    with open("temp.wav", "wb") as  f:
        f.write(audio.get_wav_data())
        print("Audio saved")

    segs,info = model.transcribe("temp.wav", language= "en")
    text = " ".join([s.text for s in segs])
    return text