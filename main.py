from environs import Env
import requests
import datetime

# ================== SOZLAMALAR ==================
env = Env()
env.read_env()

# API kalitlari
MUXLISA_KEY = env.str("MUXLISA_AI_KEY")
UZBEKVOICE_KEY = env.str("UzbekVoice_AI_KEY")

# ================== LOG FUNKSIYASI ==================
def log_xato(funk_nomi, xabar):
    vaqt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("ai_assistant_log.txt", "a", encoding="utf-8") as f:
        f.write(f"[{vaqt}] {funk_nomi} - {xabar}\n")

# ================== UZBEKVOICE - Nutqdan Matnga (STT) ==================
def uzbekvoice_stt(api_key, fayl_yoli):
    url = 'https://uzbekvoice.ai/api/v1/stt'
    headers = {"Authorization": f"Bearer {api_key}"}
    data = {"return_offsets": True, "run_diarization": False, "language": "uz", "blocking": True}

    try:
        with open(fayl_yoli, "rb") as f:
            files = {"file": ("audio.mp3", f)}
            javob = requests.post(url, headers=headers, files=files, data=data)

        if javob.status_code == 200:
            return javob.json().get("result", {}).get("text", "")
        elif javob.status_code == 402:
            log_xato("UzbekVoice STT", "Balans yetarli emas.")
            return "Balansingiz yetarli emas. UzbekVoice.ai panelidan toldiring."
        elif javob.status_code == 401:
            log_xato("UzbekVoice STT", "Noto‘g‘ri API kalit.")
            return "API kalit noto‘g‘ri. Iltimos tekshiring."
        else:
            log_xato("UzbekVoice STT", f"Xato {javob.status_code} - {javob.text}")
            return f"Xato: {javob.status_code} - {javob.text}"

    except FileNotFoundError:
        return f"Fayl topilmadi: {fayl_yoli}"
    except requests.exceptions.Timeout:
        return "So'rov vaqti tugadi. API javobi kelmadi."

# ================== UZBEKVOICE - Matndan Nutqqa (TTS) ==================
def uzbekvoice_tts(api_key, matn, fayl_nomi="speech.wav"):
    url = "https://uzbekvoice.ai/api/v1/tts"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    payload = {"text": matn, "model": "lola", "blocking": True}

    javob = requests.post(url, headers=headers, json=payload)
    if javob.status_code == 402:
        log_xato("UzbekVoice TTS", "Balans yetarli emas.")
        return "Balansingiz yetarli emas. UzbekVoice.ai panelidan toldiring."
    elif javob.status_code == 401:
        log_xato("UzbekVoice TTS", "Noto‘g‘ri API kalit.")
        return "API kalit noto‘g‘ri. Iltimos tekshiring."
    elif javob.status_code != 200:
        log_xato("UzbekVoice TTS", f"Xato {javob.status_code} - {javob.text}")
        return f"Xato: {javob.status_code} - {javob.text}"

    audio_url = javob.json().get("result", {}).get("url")
    if not audio_url:
        log_xato("UzbekVoice TTS", "Audio URL topilmadi")
        return "Audio URL topilmadi."

    # Audio saqlash
    audio = requests.get(audio_url)
    if audio.status_code == 200:
        with open(fayl_nomi, "wb") as f:
            f.write(audio.content)
        return f"Audio saqlandi: {fayl_nomi}"
    else:
        log_xato("UzbekVoice TTS", f"Audio yuklab bo‘lmadi: {audio.status_code}")
        return f"Audio yuklab bo‘lmadi: {audio.status_code}"

# ================== MUXLISA - Nutqdan Matnga (STT) ==================
def muxlisa_stt(api_key, fayl_yoli):
    url = "https://service.muxlisa.uz/api/v2/stt"
    headers = {"x-api-key": api_key}

    try:
        with open(fayl_yoli, "rb") as f:
            files = {"audio": (fayl_yoli, f, "audio/wav")}
            javob = requests.post(url, headers=headers, files=files)

        if javob.status_code == 200:
            return javob.text
        elif javob.status_code == 402:
            log_xato("Muxlisa STT", "Balans yetarli emas.")
            return "Balansingiz yetarli emas. Muxlisa panelidan toldiring."
        elif javob.status_code == 401:
            log_xato("Muxlisa STT", "Noto‘g‘ri API kalit.")
            return "API kalit noto‘g‘ri. Iltimos tekshiring."
        else:
            log_xato("Muxlisa STT", f"Xato {javob.status_code} - {javob.text}")
            return f"Xato: {javob.status_code} - {javob.text}"
    except FileNotFoundError:
        return f"Fayl topilmadi: {fayl_yoli}"

# ================== MUXLISA - Matndan Nutqqa (TTS) ==================
def muxlisa_tts(api_key, matn, fayl_nomi="muxlisa_speech.mp3"):
    url = "https://service.muxlisa.uz/api/v2/tts"
    headers = {"Content-Type": "application/json", "x-api-key": api_key}
    payload = {"text": matn, "speaker": 1}

    javob = requests.post(url, headers=headers, json=payload)
    if javob.status_code == 200:
        try:
            data = javob.json()
            return f"API javob: {data}"
        except ValueError:
            with open(fayl_nomi, "wb") as f:
                f.write(javob.content)
            return f"Audio saqlandi: {fayl_nomi}"
    elif javob.status_code == 402:
        log_xato("Muxlisa TTS", "Balans yetarli emas.")
        return "Balansingiz yetarli emas. Muxlisa panelidan toldiring."
    elif javob.status_code == 401:
        log_xato("Muxlisa TTS", "Noto‘g‘ri API kalit.")
        return "API kalit noto‘g‘ri. Iltimos tekshiring."
    else:
        log_xato("Muxlisa TTS", f"Xato {javob.status_code} - {javob.text}")
        return f"Xato: {javob.status_code} - {javob.text}"

# ================== ASOSIY MENYU ==================
def menu():
    while True:
        print("\n=== AI ASSISTENT MENYUSI ===")
        print("1. UzbekVoice.ai - Matnni nutqqa (TTS)")
        print("2. UzbekVoice.ai - Nutqni matnga (STT)")
        print("3. Muxlisa - Matnni nutqqa (TTS)")
        print("4. Muxlisa - Nutqni matnga (STT)")
        print("0. Chiqish")
        tanlov = input("Tanlovingizni kiriting (0-4): ")

        if tanlov == "1":
            matn = input("Matn kiriting: ")
            print(uzbekvoice_tts(UZBEKVOICE_KEY, matn))
        elif tanlov == "2":
            fayl = input("Audio fayl yo'lini kiriting: ")
            print("Transkripti:", uzbekvoice_stt(UZBEKVOICE_KEY, fayl))
        elif tanlov == "3":
            matn = input("Matn kiriting: ")
            print(muxlisa_tts(MUXLISA_KEY, matn))
        elif tanlov == "4":
            fayl = input("Audio fayl yo'lini kiriting: ")
            print("Transkripti:", muxlisa_stt(MUXLISA_KEY, fayl))
        elif tanlov == "0":
            print("Dastur tugadi. Xayr!")
            break
        else:
            print("Noto'g'ri tanlov. Qayta urinib ko'ring.")

if __name__ == "__main__":
    menu()
