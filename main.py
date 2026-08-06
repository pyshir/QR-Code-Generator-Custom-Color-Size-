# Project: Generate QR-Code in preffered color and size

import qrcode

def int_convert(rgb_str_list):
    rgb_int_list = []
    for i in rgb_str_list:
        rgb_int_list.append(int(i))


    return tuple(rgb_int_list)


if __name__ == "__main__":

    user_data = input(f'Input your Data :\n = ')
    f_color = input('Foreground Color: (RGB color, i.e.: 255,255,255) :\n = ')
    b_color = input('Background Color: (RGB color, i.e.: 255,255,255) :\n = ')
    box_size = int(input('Enter QR code size: (10-15 is Standard) :\n = '))
    border_size = int(input('Enter QR code Border size: (2-5 is Standard) :\n = '))
    f_color = int_convert(f_color.split(","))
    b_color = int_convert(b_color.split(","))

    qr = qrcode.QRCode(
        error_correction = qrcode.constants.ERROR_CORRECT_H,
        box_size = box_size,
        border = border_size
    )

    qr.add_data(user_data)
    qr.make(fit=True)

    img = qr.make_image(fill_color = f_color, back_color = b_color)

    img.save('img.png')