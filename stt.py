# from environs import Env
# import requests

# env = Env()
# env.read_env()

# api_key = env.str("MUXLISA_AI_KEY")

# audio_path = input("Audio fayl nomini kiriting (masalan: audio.wav): ")

# url = "https://service.muxlisa.uz/api/v2/stt"
# headers = {
#     "x-api-key": api_key
# }

# files = {
#     "audio": (audio_path, open(audio_path, "rb"), "audio/wav")
# }

# response = requests.post(url, headers=headers, files=files)

# print(response.text)
