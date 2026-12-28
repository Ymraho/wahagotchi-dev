# Changelog Krawallgotchi (Umsetzung)

## Paket A: Fraktionswahl und Begriffe (vorläufig)

**Backup vor Paket A:** Branch `backup/pre-paket-a-fraktionswahl`, Commit 802a3de (geprüft).

**Geändert:** `index.html`
- Beim ersten Start Auswahl: Ork oder Mensch. Die Wahl gilt für den Spielstand.
- Der Lehrgang startet erst nach der Wahl und behält die Fraktion.
- „Neu anfangen“ behält die Fraktion.
- Ork-Texte unverändert im Satz `NAMEN_ORK`. Neuer Satz `NAMEN_MENSCH` mit Imperiale Garde, Stahl, Stufen Rekrut bis Chapter Master, Verbrauchs- und Werte-Begriffen, Knöpfen und Lehrgangsstart.
- Umschalter `setFraktion()` füllt die aktiven Texte. Beschriftungen laufen über `namenAnzeigen()`.

**Entscheidungen, die noch zu bestätigen sind**
- Die bestehende Fraktionskennung `fraktion` (0 oder 1) wird genutzt. Mensch = 1. Die Stufenkurve für Mensch nutzt aktuell die Tabelle für Index 1. Das ist eine vorläufige Zuordnung und muss mit der Balance geklärt werden.
- Die menschlichen Stufennamen sind Platzhalter, siehe Konzeptplanung.

**Noch offen in Paket A**
- Mensch-Satz: Gegner, Gegenstände, Sprüche, Lehrgang (außer Startzeile) und Erklärungen greifen noch auf den Ork-Text zurück. Die Gegner-Namen sind also im Menschen-Pfad noch Ork-Namen.
- Trennung von Ausrüstung und Ersatzteilen folgt in Paket C.

**Tests**
- Syntaxprüfung des Spielskripts: bestanden.
- Umschaltung der Texte im isolierten Test: bestanden. Längenlimits (Knöpfe 13, Werte 10, Stufen 28) eingehalten.
- Nicht getestet: Darstellung im Browser, Mobilbreite, Offline-Start, Migration alter Stände. Das folgt über die Test-URL.
