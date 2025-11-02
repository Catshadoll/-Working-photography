from PIL import Image
import os

for num in range(5):
    folder_name = f"photo_end_{num}"
    os.makedirs(folder_name, exist_ok=True)
    print(f"Создана папка: {folder_name}")
    photo_file = Image.open(f"photo_{num}.jpg")
    vk = photo_file.resize((1400, 1000))
    inst = photo_file.resize((1080, 1080))
    coordinates = (20, 0, inst.width-20, inst.height)
    cropped = inst.crop(coordinates)
    fb = photo_file.resize((1200, 628))
    vk.save(f"{folder_name}\photo_vk.png", "png")
    inst.save(f"{folder_name}\photo_inst.png", "png")
    fb.save(f"{folder_name}\photo_fb.png", "png")
