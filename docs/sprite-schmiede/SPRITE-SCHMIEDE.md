# Sprite-Schmiede

**Entscheidung:** Die Figur wird nicht mehr aus Voxeln nachgebaut. Quelle ist das vorhandene Pixelbild aus dem Spiel. Das ersetzt für Figuren das Sprite Stacking.

## Ablauf
1. Figur freistellen (`crop.png`, `mask.npy`).
2. In Teile mit Gelenken zerlegen: Ohren, Kopf, Rumpf, Schurz, Ober- und Unterarme, Beine. Teile laufen unter dem Nachbarteil weiter, damit keine Lücken entstehen.
3. Farben auf eine feste Palette legen. Hautfarbe ist ein Farbsatz (`gruen`, `orange`).
4. Pose als Zahlenzeile (Winkel und Versatz je Gelenk).
5. Jeder Zielpunkt entsteht durch Mehrheit aus 64 Proben, dazu dunkle Kontur.
6. Randkorrektur: Passt eine Pose nicht in die Zelle, bricht der Bau mit Fehler ab.

## Ergebnis nach Vertrag v2
- Kampf: 96 x 128, 30 Bilder (idle 4, walk 6, melee 6, ranged 6, hit 2, death 6), höchstens 34 Farben, Anker (48, 122).
- Nahansicht (Erweiterung des Vertrags): 192 x 256, idle mit 24 Bildern samt Blinzeln und Ohrzucken, Anker (96, 244).
- Die JSON-Dateien enthalten je Bild die Lage von Kopf, Hals, Brust, Hüfte, Schultern, Ellbogen und Händen. Daran werden Rüstung und Waffen befestigt.

## Erweitern
- Ersatzteil: neues Teil `bio_<name>` am selben Gelenk zeichnen.
- Neue Bewegung: Liste mit Posen ergänzen.
- Neuer Rang: eigenes Bild, eigene Teilumrisse und Gelenke. Posen als Startwert übernehmen, Winkel anpassen.

## Offen
- Quelle ist ein Screenshot. Für die Endfassung `grafik/orks.webp` direkt verwenden.
- Vertrag verlangt Bionik als eigene Ebene. Zurzeit ist sie fest in einen zweiten Atlas gerechnet.
- Rüstung und Waffen fehlen. Ansicht ist frontal, nicht seitlich.
- Der Hex-Prototyp nutzt die neue Figur nur für den Grot; er hat noch keine Todesanimation.
