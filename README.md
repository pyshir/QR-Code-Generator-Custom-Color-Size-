# 🎨 QR Code Generator (Custom Color & Size)

📞 Contact the Developer

Name: Jahid
WhatsApp: +8801309495010


A simple Python project to generate QR codes with **custom foreground color**, **background color**, **box size**, and **border size**.

## ✨ Features

* Generate QR codes from any text or URL
* Custom foreground color (RGB)
* Custom background color (RGB)
* Adjustable QR code size
* Adjustable border size
* Saves the generated QR code as `img.png`

---

## 📦 Requirements

* Python 3.x
* qrcode

Install the required package:

```bash
pip install qrcode[pil]
```

---

## 🚀 Usage

Run the script:

```bash
python main.py
```

Example:

```text
Input your Data :
= https://github.com/username

Foreground Color (RGB):
= 0,0,0

Background Color (RGB):
= 255,255,255

Enter QR code size:
= 10

Enter QR code Border size:
= 4
```

The generated QR code will be saved as:

```text
img.png
```

---

## 📁 Project Structure

```text
.
├── main.py
├── img.png
└── README.md
```

---

## 🎨 RGB Color Examples

| Color  | RGB           |
| ------ | ------------- |
| Black  | `0,0,0`       |
| White  | `255,255,255` |
| Red    | `255,0,0`     |
| Green  | `0,255,0`     |
| Blue   | `0,0,255`     |
| Yellow | `255,255,0`   |
| Purple | `128,0,128`   |
| Cyan   | `0,255,255`   |

---

## 📝 Example

**Input**

```text
Data: https://openai.com
Foreground: 0,0,255
Background: 255,255,255
Box Size: 10
Border: 4
```

**Output**

A blue QR code will be generated and saved as `img.png`.

---

## 🛠️ Built With

* Python
* qrcode
* Pillow (installed with `qrcode[pil]`)

---

## 📄 License

This project is open source and available under the **MIT License**.

---

⭐ If you found this project useful, consider giving it a **Star** on GitHub!
