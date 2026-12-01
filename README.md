# QR Code Generator

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Pillow-Image%20Output-yellow)

A simple **Python command-line tool** that converts any text, URL, or string into a crisp black-on-white PNG QR code — type what you want to encode, name the file, done.

Part of my daily mini-project streak (Day 6) and the **1000 Projects** ladder.

## ✨ Features

- **Anything encodable** — URLs, plain text, Wi-Fi strings, contact details, whatever fits in a QR code
- **Smart filenames** — type `myqr` and it saves `myqr.png`; type `myqr.png` and it keeps it
- **Crash-proof input** — empty text gets a friendly re-ask, never a traceback
- **Make-another loop** — generate as many codes as you want in one session
- **Clean output** — box_size 10, border 4, high-contrast black on white for reliable scanning

## 🚀 Getting Started

```bash
git clone https://github.com/prasadkumar13/qr-code-generator.git
cd qr-code-generator
pip install -r requirements.txt
python qr_generator.py
```

## 🖥️ Example Session

```
Enter the text or link to encode: https://github.com/prasadkumar13
Enter a file name: my-github
QR code saved to: ...\qr-code-generator\my-github.png
Make another? (y/n): n
```

The repo includes `test-qr.png` — a sample code pointing at my GitHub profile. Scan it and see.

## ⚙️ How It Works

1. `main()` asks for the text and filename, looping until the input is valid
2. `make_qr(data, filename)` builds the code with the `qrcode` library (ERROR_CORRECT defaults, version auto-fit)
3. **Pillow** renders the matrix to a PNG and saves it next to the script

## 📁 Project Structure

```
├── qr_generator.py    # make_qr() + interactive main loop
├── requirements.txt   # qrcode, pillow
└── test-qr.png        # Example output
```

## 👨‍💻 Author

**Prasad Kumar Pradhan** — CSE (AI & ML) undergraduate at GITA Autonomous College, Bhubaneswar.

- GitHub: [@prasadkumar13](https://github.com/prasadkumar13)
- LinkedIn: [prasad-kumar](https://www.linkedin.com/in/prasad-kumar-b47bb7378)
