from pathlib import Path

import qrcode


def main():
    url = input("Enter a URL: ").strip()
    if not url:
        raise SystemExit("Enter a URL to generate a QR code.")

    output = Path("qrcode.png")
    qrcode.make(url).save(output)
    print(f"Saved QR code to {output.resolve()}")


if __name__ == "__main__":
    main()
