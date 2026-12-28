# PLAN.md: Krawallgotchi Umsetzung Teil 1 (Menschen)

Quelle: Krawallgotchi-Plan-Teil1-Menschen.md (einzige Quelle der Wahrheit)

## Repo-Stand

- Dev-Repo: ymraho/wahagotchi-dev, Branch main
- SHA von main vor P0-Start (28.12.2026, 21:55 Uhr): 4fd4a893b6673cdbc926b750b02fe976d80fc083 (geprüft: Commit existiert)
- Kein Backup-Branch. Zurücksetzen nur per Revert-Commit, nie per Force-Push.
- Live-Repo ymraho/wahagotchi und prototyp/ bleiben unberührt. Kein Push nach prototyp/ ohne Freigabe.

## Paketstatus

| Paket | Inhalt | Status | Stand |
|---|---|---|---|
| P0 | Fraktionswahl, Datenmodell, Textort je Fraktion, Sperrung Mensch, Pflicht-Lehrgang | Code auf main committed (2ba6ab4). Im Browser nicht getestet. | 28.12.2026 |
| P1a | Menschen-Logik | ausstehend | |
| P1b | Ork-Bilder | ausstehend | |
| P1c | Mensch-Bilder | ausstehend | |
| P2 | Integration | ausstehend | |
| P3 | Prüfung | ausstehend | |
| P4 | Lieferung nach prototyp/ | ausstehend, braucht Freigabe | |

## P0: umgesetzt (index.html)

- Commit cc903a1: Ork-Texte als NAMEN_ORK, Ränge Ork 4 und 5 nach Plan (Big Boy, Boss), FRAKTIONEN, NAMEN_MENSCH (Ränge Rekrut bis Lord-Kommandant, Ressource Stahl), TEXTE je Fraktion, fraktionSetzen() beim Start, Fraktionswahl beim Erststart.
- Commit aa630b1: Anzeigename Mensch "Imperiale Wacht", XP-Schwellen Mensch wie Ork, Fraktionswahl ohne Abbruch (Escape nur im Dev), Lehrgang beim Erststart Pflicht. Überspringen und Abbruch im Lehrkampf nur im Dev (VORSCHAU). Replay über Mehr bleibt abbrechbar.
- Commit 2ba6ab4: Startfrage "Wer bist du?" mit Auswahl Menschen (gesperrt, ohne Zusatz) und Orks, Menschen zuerst.
- Neu anfangen: keine Fraktionswahl, nur beim Erststart.
- Prüfung: Syntaxcheck bestanden. Kein Test im Browser.

## Entscheidungen

1. Name Mensch: Imperiale Wacht (Vorschlag, bestätigt). Anzeige in der Auswahl: Menschen.
2. XP-Schwellen Mensch: wie Ork (bestätigt).
3. Fraktionswahl nur beim Erststart (bestätigt).
4. Lehrgang ist Pflicht. Ausnahme: Dev-Version (bestätigt).
5. Beschriftung gesperrter Mensch-Option: ohne Zusatz (bestätigt).
6. Erledigt: Rangnamen Mensch und Ork (Plan Abschnitt 2). Keine Magier-Einheiten in Teil 1.

## Offen

1. Offen aus Plan 6.3: ob P1b und P1c parallel laufen.
2. Offen: Commit direkt auf main. Bei Wunsch nach Arbeitsbranch in den nächsten Paketen umstellen.

## Protokoll

- 28.12.2026: PLAN.md angelegt (ecd9004). SHA vorher 4fd4a893b6673cdbc926b750b02fe976d80fc083.
- 28.12.2026: P0 auf main committed (cc903a1). SHA vorher ecd9004.
- 28.12.2026: PLAN.md mit P0-Stand (4df73eb). SHA vorher cc903a1.
- 28.12.2026: P0-Nachtrag mit Entscheidungen (aa630b1). SHA vorher 4df73eb.
- 28.12.2026: PLAN.md mit Entscheidungen (647e64e). SHA vorher 4df73eb.
- 28.12.2026: Startfrage umbenannt (2ba6ab4). SHA vorher 647e64e.
