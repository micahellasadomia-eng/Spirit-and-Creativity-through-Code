from PIL import Image, ImageDraw, ImageFont

img = Image.open("me.jpg")
new_width = 800
new_height = int(img.height * new_width / img.width)
img = img.resize((new_width, new_height))

width, height = img.size
background = Image.new("RGB", (width, height), "white")
background.paste(img, (0, height - img.height))

draw = ImageDraw.Draw(background)
font = ImageFont.truetype("arial.ttf", 35)

banner_height = 150
draw.rectangle([0, 0, width, banner_height], fill="white")

line1 = '"IF ATHLETE → PLAY HARD"'
line2 = '"ELSE IF CRUSH == PLAYER → FALL HARD"'

draw.text((165, 20), line1, font=font, fill="black")
draw.text((38, 80), line2, font=font, fill="black")

background.save("poster_result.png")
background.show()
