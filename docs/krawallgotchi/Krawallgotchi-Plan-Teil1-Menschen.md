# Krawallgotchi: Plan Teil 1 für die Menschen (plus Orks und Bilder)

Stand: 28.12. Status: Plan, noch keine Code-Änderungen. Dieses Dokument ist die Übergabe für die Umsetzung.

## 1. Ziel und Abnahme

Am Ende muss gelten:
- Beim Spielstart wählt man Ork oder Mensch. Aktuell ist nur Ork spielbar, Mensch ist sichtbar, aber gesperrt ("bald").
- Ein Mensch startet auf Rang 1 und steigt über 6 Ränge bis zum höchsten Rang auf.
- Die Aufgaben stimmen (siehe Abschnitt 3). Beten füllt Glauben.
- Ressource ist Stahl, Ränge und Sprache sind WH40K-nah.
- Bilder: Mensch-Figuren und Ork-Einheiten sind pixelig im selben Stil wie der Baum aus der Vorlage.
- Teil 2 (Globus) wird nach der letzten persönlichen Stufe freigeschaltet, für Menschen wie für Orks.

Abnahme-Test: Ein Mensch und ein Ork durchlaufen Teil 1 vom ersten bis zum letzten Rang ohne Fehler. Jeder Aufgabentyp wird mindestens einmal ausgeführt.

## 2. Ränge (bestätigt)

| Stufe | Ork | Mensch |
|---|---|---|
| 1 | Rotzling | Rekrut |
| 2 | Klaufinga | Gardist |
| 3 | Kloppa | Veteran |
| 4 | Big Boy | Sergeant |
| 5 | Boss | Hauptmann |
| 6 | Da Ganz Große | Lord-Kommandant |

Es gibt in Teil 1 keine Magier- oder Weirdboy-Einheiten. Die Bilder Wahnrufer und Wahnsinns-Schütze gehören daher nicht zu Teil 1. Die Mech-Bilder (Krallenboss, Walker) sind für Teil 2 vorgesehen.

## 3. Aufgaben Mensch (verbindlich)

- **Beten** (Grundaktion): füllt Glauben.
- **5 min Versorgungsgang**: bringt Rationen (Nahrung) oder Stahl, kein Risiko.
- **30 min Patrouille**: Drop-Chance auf Ausrüstung, Verletzungsrisiko.
- **2 h Bergung**: Ressourcen und Verbündete.
- **8 h Befreiungsschlag**: Kampf gegen Orkeinheiten, höchste Belohnung.

Glauben ersetzt bei den Menschen das Kloppen der Orks als Kernwert.

## 4. Pakete

Die Pakete sind nach Abhängigkeit geordnet. Pakete mit gleicher Nummer dürfen parallel laufen.

- **P0 Gemeinsame Grundlage (zuerst, blockiert alles):** Fraktionswahl am Spielstart, Datenmodell für Fraktion, Rang und Aufgaben, Sperrung der Menschen-Option. Ein gemeinsamer Ort für Texte (WH40K-Wording je Fraktion).
- **P1a Menschen-Logik:** Aufgaben (Abschnitt 3), Glauben und Stahl, Rangaufstieg, Gegenstandsstufen Normal bis Legendär, getrenntes Inventar.
- **P1b Orks-Bilder:** Ork-Einheiten aus dem Archiv (7 Bewegungsbilder) pixelig machen, Palette begrenzen, Rasterung wie beim Baum. Danach gleiche Passform-Prüfung wie bei Menschen.
- **P1c Menschen-Bilder:** Mensch-Stufenreihe aus den vorhandenen Pixelvorlagen übernehmen und auf Stufen 1 bis 6 prüfen.
- **P2 Integration:** Ork und Mensch laufen im selben Spiel durch. Gemeinsame Ansicht, Ränge, Speicherstand.
- **P3 Prüfung:** Abnahme nach Abschnitt 1, Passform in allen Stufen (gerendert, im Stand und im Schlag), Handy-Breite.
- **P4 Lieferung:** Push nach `prototyp/` im Dev-Repo nach Freigabe. Live-Repo bleibt unberührt.

Parallel möglich: P1a, P1b und P1c nach P0. Sequenziell nötig: P0 vor allem, P2 nach P1, P3 nach P2.

## 5. Vorgehen und Sicherheit

- Vor jeder Änderung am Dev-Repo den aktuellen Commit-SHA von `main` in PLAN.md notieren und prüfen, dass er existiert (Regel "Kein Backup, kein Mitleid"). Kein eigener Backup-Branch mehr. Zurücksetzen per Revert-Commit, nie per Force-Push.
- Jeder Paketstand wird in `PLAN.md` mit Datum und Status festgehalten.
- Abweichungen von den Repo-Regeln (Commit auf main) werden in der Commit-Nachricht begründet.

## 6. Offene Entscheidungen

1. Erledigt: Rangnamen Mensch und Ork bestätigt (Abschnitt 2).
2. Erledigt: Ork-Ränge bestätigt, keine Magier-Einheiten in Teil 1.
3. Ob P1b und P1c als zwei Agenten laufen sollen oder in einem Agenten nacheinander.
