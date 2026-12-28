# Entwurf: Rüstung anlegen (Teil 1)

Status: Entwurf, noch nicht umgesetzt. Die Wörter in Anführungszeichen sind Platzhalter, bis der Wording-Skill sie je Fraktion festlegt.

## Ziel
Der Spieler legt Rüstungsteile an, sieht sofort die Wirkung und versteht, warum ein Teil nicht geht.

## Ort
- Menü „Ausrüstung“, Seite „Rüstung“ (im Code heute `tracht`).
- Die Waffen-, Krempel- und Kopf-Plätze der Tasche bleiben unverändert.

## Aufbau der Seite
1. Figur oben mit sechs Plätzen: Kiefer, Schultern, Brust, Arme, Gürtel, Beine.
2. Ein Platz antippen öffnet die Liste der Teile für genau diesen Platz.
3. Jedes Teil zeigt: Seltenheit, Härte, Werte (Wucht, Panzung, Dickkopf, Tempo, Glück, Raffgier, Ruhm) und Set-Zugehörigkeit.
4. Sortierung: angelegt zuerst, dann nach Wert.

## Anlegen
- Antippen legt das Teil an. Ist der Platz belegt, wird das alte Teil abgelegt. Es gibt immer höchstens ein Teil je Platz.
- Ein Teil ohne Platz, der nicht genutzt werden kann, zeigt den Grund: Kiefer fehlt, Arme fehlen, Beine fehlen.
- Bestätigung nach dem Anlegen: kurzer Text, je Fraktion (Platzhalter: „Sitzt.“).

## Sets
- Sind zwei oder mehr gleiche Sets angelegt, zeigt die Seite den Bonus an.
- Die Boni je Anzahl stehen im Entwurf unter „Set-Boni (Vorschlag)“, bis bestätigt.

## Ersatzteile und Bionik
- Ersatzteile zählen als Körperteil, nicht als Rüstung.
- Anzeige: Ersatzteil neben dem Platz, damit klar ist, was ersetzt wurde.

## Startausrüstung Mensch
- Gewehr in der Waffe, dazu Rüstung in den Plätzen: Weste (Brust), Helm (Kopf der Tasche, nicht Rüstung), Stiefel (Beine).
- Offen: Ob Helm und Stiefel Teile der Rüstung sind oder Tasche-Plätze.

## Bilder
- Die vorhandenen Mensch-Rüstungen werden übernommen. Der Plan P1c nutzt sie.

## Set-Boni (Vorschlag, offen)
| Teile im Set | Bonus heute | Vorschlag |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 6 | 6 |
| 3 | 6 | 14 |
| 4 | 14 | 22 |
| 5 | 14 | 30 |
| 6 | 30 | 45 |

## Offen
- Wording für Rüstung und Anlegen je Fraktion.
- Startausrüstung Mensch: Helm und Stiefel als Rüstung oder Tasche.
- Set-Boni: Zahlen bestätigen.
- Kampfsystem wird später überarbeitet (siehe PLAN.md).
