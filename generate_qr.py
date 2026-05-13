import qrcode

url = "http://127.0.0.1:5050/verify?id=NPTEL26CS81S450500721"

img = qrcode.make(url)

img.save("static/qr.png")

print("QR Generated Successfully")