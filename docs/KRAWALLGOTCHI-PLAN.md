# Krawallgotchi – Planung: Fraktionen, Begriffe, Inventar, Weltkarte, Testweg

Status: Planung. Dieses Dokument ändert keinen Spielcode.
Backup vor dieser Änderung: Branch `backup/pre-krawallgotchi-plan`, Commit 9b0fb980fb0e978cbe7c81e8de0c38abb504e27c (geprüft: alle Dateien identisch zum Feature-Branch).

## 1. Verbindliche Entscheidungen

- **Fraktionswahl beim Start:** Ork oder Mensch. Begriffe, Texte und Sprachstil richten sich nach der gewählten Fraktion. Die Wahl gilt für den Spielstand.
- **Ork:** Ressource „Schrott“. Ränge: Rotzling, Klaufinga, Kloppa, Fetta Kloppa, Krawallboss, Da Ganz Große. Gegenstandsstufen: Schrott, Brauchbar, Prächtig, Legendär, Relikt. Sprache wie bisher, angelehnt an Warhammer 40K.
- **Mensch:** Ressource „Stahl“ (fest). Gegenstandsstufen: Normal bis Legendär (Zwischenstufen offen). Sprache im Warhammer-40K-Stil.
- **Inventar und bionische Erweiterungen sind pro Fraktion getrennt.** Orks tragen nur Ork-Ausrüstung und Ork-Ersatzteile. Menschen tragen nur Mensch-Ausrüstung und Mensch-Ersatzteile.
- **Weltkarte:** 3D-Globus nach dem Bedienprinzip von osirisai.live, im Grimdark-Look. Der Globus wird neu gebaut, da kein Prototyp im Repo liegt. Festungspunkte: Orks grün, Menschen blau.
- **Testweg:** GitHub-Pages-Testversion aus `ymraho/wahagotchi-dev`. Das Live-Spiel liegt in einem anderen Repo und bleibt unberührt.
- **Langdock Code:** Zugang wird beim Workspace-Admin angefragt (Status offen).

## 2. Zielbild

Eine Anwendung mit zwei spielbaren Fraktionen. Beide nutzen dieselbe Spiellogik, aber eigene Texte, eigene Ressourcen, eigene Ausrüstung und eigene Bionik. Neue Rüstungen, Stufen und Klassen sollen ohne Umbau ergänzbar sein.

## 3. Arbeitspakete mit Abnahmekriterien

### A. Fraktionswahl und Begriffe
- Startbildschirm mit Auswahl Ork oder Mensch.
- Begriffe je Fraktion in getrennten Datensätzen, alle sichtbaren Texte aus einer Quelle.
- **Abnahme:** Beide Fraktionen starten. Im Menschen-Pfad erscheint kein Ork-Begriff und umgekehrt. Ein alter Spielstand lädt als Ork.

### B. Spielstand-Format
- Neues Feld `fraktion`, Formatversion erhöhen, Prüfsumme, strikte Validierung, Migration alter Stände.
- **Abnahme:** Alte Stände laden als Ork. Neue Stände überleben Reload sowie Export und Import. Fehlerhafte Daten werden abgewiesen. Vor der Migration existiert ein Export.

### C. Getrenntes Inventar
- Ausrüstung und Ersatzteile je Fraktion mit eigener Kennung. Fraktionsfremde Teile sind nicht anlegbar.
- Rüstungsslots bleiben deaktiviert, solange das zugehörige Körperteil fehlt.
- **Abnahme:** Ein Ork kann keinen Mensch-Gegenstand anlegen und umgekehrt. Ersatzteile lassen sich nur am passenden Körperteil einbauen.

### D. Körper-Ansicht (X-ray-Layout)
- Figur mittig, Slots links und rechts, Statusfarben, einheitlicher Rahmen. Das Konzeptbild dient als Referenz.
- **Abnahme:** Gerendert geprüft: nackt, fehlende Arme, Beine, Augen, Ohr und Kiefer, alle Ersatzteile, alle Rüstungssets, im Stand und im Schlag. Nichts schwebt, es gibt keine Lücken. Auf Mobilbreite bleibt alles lesbar.

### E. Weltkarte (Globus)
- Drehbarer 3D-Globus. Landdaten werden offline mitgeliefert, Lizenz vorher prüfen. Besitz in Grün (Orks) und Blau (Menschen), Festungen mit Zahlen, Märsche mit Ankunftszeit.
- **Abnahme:** Start ohne Netz. Bedienung per Maus und Touch. Eroberungen und laufende Märsche überleben Reload sowie Export und Import.

### F. Testweg
- Pages-Vorschau aus `wahagotchi-dev`. Versionsnummer ist im Spiel sichtbar.
- Installation als App: auf dem iPhone über Safari „Zum Home-Bildschirm“, auf Android über Chrome „Installieren“.
- **Abnahme:** Die Vorschau-URL lädt auf iPhone und Android. Nach der Installation startet das Spiel offline. Die angezeigte Version stimmt mit dem Commit überein.

### G. Tamagotchi-Basis prüfen
- Erfolgt nach den Paketen A bis C, damit die Prüfung auf dem neuen Stand läuft.

## 4. Technische Alternativen

- **Globus:** Eigene Canvas-Umsetzung ohne externe Laufzeit-Abhängigkeit (passt zu AGENTS.md) gegenüber einer fertigen 3D-Bibliothek, die lokal eingebunden wird. Entscheidung erst nach Lizenzprüfung.
- **Code-Struktur:** Die bestehende `index.html` schrittweise in klar abgegrenzte Dateien aufteilen, statt einen neuen Monolithen zu schreiben. Das begrenzt Regressionsrisiken.

## 5. Prozess pro Arbeitspaket

1. Backup-Branch anlegen und Hashes prüfen.
2. Zielbild und Abnahme ins Changelog schreiben.
3. Umsetzung in einem Draft-Pull-Request.
4. Rendertest auf Mobilbreite und auf der Test-URL.
5. Freigabe durch dich. Kein Merge auf `main` ohne Freigabe.

## 6. Offene Punkte

- Zwischenstufen und Namen der menschlichen Gegenstände.
- Menschliche Ränge vom Rekruten bis zum Chapter Master: Konzept fehlt noch.
- Abbildung der Ork-Bestandsstufen auf die gemeinsame Skala.
- Lizenz der Landdaten für den Globus.
- Alle Balancingwerte sind vorläufig.
