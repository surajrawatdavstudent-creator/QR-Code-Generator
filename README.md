# QR Code Generator

A Python command-line tool that turns a URL into a PNG QR code.

![Scannable QR code for example.com](media/example-qr.svg)

Sample output for `https://example.com`.

## Run locally

From the repository directory, run:

```bash
python -m pip install -r requirements.txt
python Project.py
```

Enter a URL such as `https://example.com`. The script writes `qrcode.png` in the current directory. Scan it with a phone to check the destination. Each run replaces the previous PNG in that directory.

[Python script](Project.py) · [Dependency](requirements.txt)
