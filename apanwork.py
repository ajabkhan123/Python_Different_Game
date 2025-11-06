import qrcode as qr
img=qr.make("https://pointwork.000webhostapp.com/wp-admin/")
img.save("wscube_wordpress.png")