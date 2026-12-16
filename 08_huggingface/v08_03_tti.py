import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="fal-ai",
    api_key=os.environ["HF_TOKEN"],
)

q = input("생성할 이미지를 설명해주세요 : ")

# output is a PIL.Image object
image = client.text_to_image(
    q,
    model="black-forest-labs/FLUX.1-dev",
)

image.save("./tti_result.jpg")
print("이미지 생성")