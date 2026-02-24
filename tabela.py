from PIL import Image, ImageDraw, ImageFont
import json

def gerar_tabela():

    with open("database.json","r") as f:
        dados = json.load(f)

    times = sorted(dados["times"], key=lambda x: x["pontos"], reverse=True)

    img = Image.new("RGB",(900,600),(15,15,15))
    draw = ImageDraw.Draw(img)

    titulo = ImageFont.truetype("arial.ttf",50)
    fonte = ImageFont.truetype("arial.ttf",28)

    draw.text((250,20),"SEASON 1 RANKING",(255,255,255),font=titulo)

    y = 120

    for i,time in enumerate(times):
        texto = f"{i+1}° {time['nome']} - {time['pontos']} PTS"
        draw.text((150,y),texto,(0,255,170),font=fonte)
        y += 40

    img.save("tabela.png")