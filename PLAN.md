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
| P0 | Fraktionswahl, Datenmodell, Textort je Fraktion, Sperrung Mensch | Code auf main committed (cc903a1). Im Browser nicht getestet. | 28.12.2026 |
| P1a | Menschen-Logik | ausstehend | |
| P1b | Ork-Bilder | ausstehend | |
| P1c | Mensch-Bilder | ausstehend | |
| P2 | Integration | ausstehend | |
| P3 | Prüfung | ausstehend | |
| P4 | Lieferung nach prototyp/ | ausstehend, braucht Freigabe | |

## P0: umgesetzt (index.html, Commit cc903a1)

- Ork-Texte: NAMEN wird zu NAMEN_ORK.
- Ränge Ork 4 und 5 nach Plan Abschnitt 2: Big Boy und Boss (vorher Fetta Kloppa und Krawallboss). Auch in der Erfolgsliste angepasst.
- Fraktionsdaten: FRAKTIONEN mit Ork (spielbar) und Mensch (gesperrt, bald).
- Menschen-Texte: NAMEN_MENSCH mit Rängen Rekrut bis Lord-Kommandant und Ressource Stahl. Aufgaben und Rest folgen in P1a.
- TEXTE je Fraktion, fraktionSetzen() beim Start.
- Erststart: Fraktionswahl. Mensch ist ausgegraut, Hinweis bald.
- Prüfung: Syntaxcheck des Skripts bestanden. Kein Test im Browser.

## Offene Entscheidungen (nicht im Code, nur markiert)

1. OFFEN: Anzeigename der Fraktion Mensch im Spiel. Im Code steht provisorisch Mensch.
2. OFFEN: XP-Schwellen für Mensch (STUFEN_XP, Index 1). Noch nicht festgelegt.
3. OFFEN: Fraktionswahl bei Neu anfangen. In P0 nur beim Erststart.
4. OFFEN: Schließt man die Fraktionswahl mit Escape, startet der Lehrgang nicht. Verhalten entscheiden.
5. Erledigt: Rangnamen Mensch und Ork (Plan Abschnitt 2). Erledigt: keine Magier-Einheiten in Teil 1.
6. Offen aus Plan 6.3: ob P1b und P1c parallel laufen.

## Protokoll

- 28.12.2026: PLAN.md angelegt (ecd9004). SHA vorher 4fd4a893b6673cdbc926b750b02fe976d80fc083.
- 28.12.2026: P0 auf main committed (cc903a1). SHA vorher ecd9004.
