import matplotlib.pyplot as plt # matplotlib — 그래프·이미지를 화면에 그려 보여주는 시각화 라이브러리
from PIL import Image, ImageEnhance, ImageOps, ImageFilter # Pillow — 이미지 열기·변환·저장 라이브러리

# 1. 이미지 불러오기
img = Image.open("04_data/captured_images/flowers.jpg")
img = img.convert("RGB") # RGBA => RGB, A : 투명 채널, PNG 투명 채널(RGBA) 제거 — 안 하면 .jpg 저장에서 오류

# 2. 이미지 증강 - 회전
img_rotated = img.rotate(90)

# 3. 이미지 증강 - 밝기 조절
enhancer = ImageEnhance.Brightness(img)
img_brightness = enhancer.enhance(0.5) # 밝기 50% 설정

# 4. 이미지 증강 - 좌우 반전
img_flip = ImageOps.mirror(img)

# 5. 이미지 증강 - 블러
img_blur = img.filter(ImageFilter.BoxBlur(radius=50))

# 6. 이미지 증강 - 모자이크
# NEAREST가 아닌 기본 방식을 쓰면 블록 경계가 부드럽게 섞여서 모자이크가 아니라 흐린 사진처럼 보임.
block = 200   # 블록 크기. 클수록 더 뭉개짐
w, h = img.size
img_mosaic = img.resize((w // block, h // block), Image.NEAREST) # 가로, 세로를 block 크기로 나눈만큼 작은 사진을 반환
img_mosaic = img_mosaic.resize((w, h), Image.NEAREST) # 가까운 픽셀을 복사해서 원본 크기로 만들기 때문에 모자이크로 보임

# 7. 시각화 - 원본·변환 결과를 한 화면에 비교
fig, ax = plt.subplots(2, 3, figsize=(20, 10)) # subplots : 행, 열, figsize : 너비, 높이

# # 5-1. 원본
# ax[0,0].imshow(img)
# ax[0,0].axis('off')
# ax[0,0].set_title("Original")

# # 5-2. 회전
# ax[0,1].imshow(img_rotated)
# ax[0,1].axis('off')
# ax[0,1].set_title("Rotated 90")

# # 5-3. 밝기
# ax[0,2].imshow(img_brightness)
# ax[0,2].axis('off')
# ax[0,2].set_title("Brightness")

# # 5-4. 좌우 반전
# ax[1,0].imshow(img_flip)
# ax[1,0].axis('off')
# ax[1,0].set_title("Flip")

# # 5-5. 블러
# ax[1,1].imshow(img_blur)
# ax[1,1].axis('off')
# ax[1,1].set_title("Blur")

# # 5-6. 모자이크
# ax[1,2].imshow(img_mosaic)
# ax[1,2].axis('off')
# ax[1,2].set_title("Mosaic")

# img_rotated.save("./img_rotated.jpg")
# img_brightness.save("./img_brightness.jpg")
# img_flip.save("./img_flip.jpg")
# img_blur.save("./img_blur.jpg")
# img_mosaic.save("./img_mosaic.jpg")

images = [img, img_rotated, img_brightness, img_flip, img_blur, img_mosaic]
titles = ["Original", "Rotated 90", "Brightness", "Flip", "Blur", "Mosaic"]

for a, im, t in zip(ax.flatten(), images, titles):
    a.imshow(im)
    a.axis('off')
    a.set_title(t)
    
save_list = {
    "img_rotated": img_rotated,
    "img_brightness": img_brightness,
    "img_flip": img_flip,
    "img_blur": img_blur,
    "img_mosaic": img_mosaic,
}

for name, im in save_list.items():
    im.save(f"04_data/captured_images/{name}.jpg")

plt.show()

print("이미지 저장이 잘 됐습니다.")