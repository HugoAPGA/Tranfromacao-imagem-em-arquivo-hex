from PIL import Image

img = Image.open("./teste.png").resize((64, 64)).convert("L")

with open("dummy.hex", "w") as f:
    for y in range(64):
        for x in range(64):
            pixel = img.getpixel((x, y))
            f.write(f"{pixel:02x}\n")
print("dummy.hex gerado com sucesso")