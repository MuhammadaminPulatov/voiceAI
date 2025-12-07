# from environs import Env
# import requests

# env = Env()
# env.read_env()

# api_key = env.str("MUXLISA_AI_KEY")

# text = input("Matn kiriting: ")

# url = "https://service.muxlisa.uz/api/v2/tts"
# headers = {
#     "Content-Type": "application/json",
#     "x-api-key": api_key
# }

# payload = {
#     "text": text,
#     "speaker": 1
# }

# response = requests.post(url, headers=headers, json=payload)

# if response.status_code == 200:
#     try:
#         data = response.json()
#         print("API javob:", data)
#     except ValueError:
#         output_file = "tts.mp3"
#         with open(output_file, "wb") as f:
#             f.write(response.content)
#         print(f"Audio tayyor: {output_file}")
# else:
#     print("Xato:", response.status_code)
#     print("Javob matni:", response.text)
