import base64
import io
import os

from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)


def dodaj_tekst(slika, tekst, pozicija):
    draw = ImageDraw.Draw(slika)
    sirina, visina = slika.size
    font = ImageFont.load_default(size=sirina // 10)

    tekst = tekst.upper()
    x = (sirina - draw.textlength(tekst, font=font)) / 2
    if pozicija == "top":
        y = 10
    else:
        y = visina - sirina // 10 - 20

    draw.text((x, y), tekst, font=font, fill="white", stroke_width=3, stroke_fill="black")


@app.route("/", methods=["GET", "POST"])
def index():
    meme = None

    if request.method == "POST":
        datoteka = request.files["image"]
        slika = Image.open(datoteka).convert("RGB")

        dodaj_tekst(slika, request.form["top_text"], "top")
        dodaj_tekst(slika, request.form["bottom_text"], "bottom")

        buffer = io.BytesIO()
        slika.save(buffer, format="PNG")
        meme = base64.b64encode(buffer.getvalue()).decode()

    return render_template("index.html", meme=meme)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
