import customtkinter as custom
import qrcode
from PIL import ImageTk,Image
import socket
root = custom.CTk()
root.title("Ip Address Qr...")

def generate_qr(ip_address,image_lbl):
    global ctk_image

    data = f"http://{ip_address}:8000"

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H, # High error correction
        box_size=15,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="darkblue", back_color="lightblue")

    img.save("ip_qrcode.png")

    pil_image = Image.open("ip_qrcode.png")

    ctk_image = custom.CTkImage(light_image=pil_image,
                                       dark_image=pil_image, # Or a different image for dark mode
                                       size=(pil_image.width, pil_image.height))
    
    image_lbl.configure(image = ctk_image)


ip_address = socket.gethostbyname(socket.gethostname())

image_lbl = custom.CTkLabel(root, text="")
image_lbl.pack()

generate_qr(ip_address,image_lbl)

root.mainloop()