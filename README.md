# Meme generator
Spletna aplikacija, ki iz naložene slike in teksta ustvari meme.

## Kako deluje
Uporabnik prek obrazca naloži sliko in vnese tekst. Flask prejme sliko in tekst. Pillow nariše tekst na vrh in dno slike. Generirana slika se prikaže v brskalniku.

## Zagon z Dockerjem
```
docker build -t meme-generator .
docker run -p 5000:5000 meme-generator
```

## Zagon z Docker Compose
```
docker compse up -d
```