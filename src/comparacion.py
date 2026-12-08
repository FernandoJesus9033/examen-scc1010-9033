from PIL import Image

antes = Image.open("salidas/grafica_inicial.png").convert("RGB")
despues = Image.open("salidas/A_decidida.png").convert("RGB")

alto = antes.height
ancho = int(despues.width * alto / despues.height)

despues = despues.resize((ancho, alto))

comparacion = Image.new("RGB", (antes.width + despues.width, alto), "white")

comparacion.paste(antes, (0, 0))
comparacion.paste(despues, (antes.width, 0))

comparacion.save("salidas/A_antes_despues.png")

print("Comparacion generada correctamente")