import os
import qrcode

# Save generated QR PNGs in the same folder as this script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def make_qr(data, filename):
    """Build a QR code image from `data` and save it as a PNG file."""
    if not filename.lower().endswith(".png"):
        filename += ".png"

    output_path = os.path.join(BASE_DIR, filename)

    # Configure QR code size, quiet border, and colors
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output_path)
    return output_path


def main():
    """Prompt the user for text and filename, generate QR codes, and loop."""
    while True:
        # Keep asking until non-empty text or link is provided
        while True:
            data = input("Enter text or link to encode: ").strip()
            if data:
                break
            print("Input cannot be empty. Please enter some text or a link.")

        filename = input("Enter output file name (e.g. myqr): ").strip()
        if not filename:
            filename = "qr_code.png"

        saved_path = make_qr(data, filename)
        print(f"QR code saved successfully: {saved_path}")

        again = input("make another? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
