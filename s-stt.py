from environs import Env
import requests

env = Env()
env.read_env()
api_key = env.str("UzbekVoice_AI_KEY")


def stt(api_key, file_path):
    url = 'https://uzbekvoice.ai/api/v1/stt'
    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    data = {
        "return_offsets": True,
        "run_diarization": False,
        "language": "uz",
        "blocking": True
    }

    try:
        with open(file_path, "rb") as f:
            files = {"file": ("audio.mp3", f)}
            response = requests.post(url, headers=headers, files=files, data=data)

        if response.status_code == 200:
            return response.json()
        elif response.status_code == 402:
            return "Balansingiz yetarli emas. UzbekVoice.ai panelidan balansni toldiring."
        else:
            return f"Request failed with status code {response.status_code}: {response.text}"

    except requests.exceptions.Timeout:
        return "Request timed out. The API response took too long to arrive."
    except FileNotFoundError:
        return f"File not found: {file_path}"


if __name__ == "__main__":
    file_path = input("Audio fayl yo'lini kiriting: ")
    result = stt(api_key, file_path)
    print(result)
