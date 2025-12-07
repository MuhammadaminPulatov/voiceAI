from environs import Env
import requests

env = Env()
env.read_env()

api_key = env.str("UzbekVoice_AI_KEY")


def tts(api_key, text):
    url = "https://uzbekvoice.ai/api/v1/tts"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    payload = {
        "text": text,
        "model": "lola",
        "blocking": True
    }

    response = requests.post(url, headers=headers, json=payload)

    if response.status_code == 402:
        raise Exception("Balansingiz yetarli emas. UzbekVoice.ai panelidan balansni toldiring.")
    elif response.status_code != 200:
        raise Exception(f"Request failed {response.status_code}: {response.text}")

    return response.json()


def save_audio(url, filename="output.wav"):
    audio = requests.get(url)

    if audio.status_code == 200:
        with open(filename, "wb") as f:
            f.write(audio.content)
        print(f"Audio saqlandi: {filename}")
    else:
        print(f"Audio yuklab bo'lmadi: {audio.status_code}")


if __name__ == "__main__":
    text = input("Matn kiriting: ")
    result = tts(api_key, text)
    audio_url = result.get("result", {}).get("url")

    if audio_url:
        save_audio(audio_url, "speech.wav")
    else:
        print("Audio URL topilmadi.")
