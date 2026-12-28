# PLAN.md: Krawallgotchi Umsetzung Teil 1 (Menschen)

Quelle: Krawallgotchi-Plan-Teil1-Menschen.md (einzige Quelle der Wahrheit)

## Repo-Stand

- Dev-Repo: ymraho/wahagotchi-dev, Branch main
- SHA von main vor P0-Start (28.12.2026, 21:55 Uhr): 4fd4a893b6673cdbc926b750b02fe976d80fc083 (geprüft: Commit existiert)
- Kein Backup-Branch. Zurücksetzen nur per Revert-Commit, nie per Force-Push.
- Live-Repo ymraho/wahagotchi und prototyp/ bleiben unberührt. Kein Push nach prototyp/ ohne Freigabe.

## Paketstatus


| Paket | Inhalt                                                                                         | Status                                                                                           | Stand      |
| ----- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ | ---------- |
| P0    | Fraktionswahl, Datenmodell, Textort je Fraktion, Sperrung Mensch, Pflicht-Lehrgang, Startfrage | Code auf main committed (2ba6ab4). Im Browser nicht getestet.                                    | 28.12.2026 |
| P1a   | Menschen-Logik                                                                                 | in Arbeit (parallel), noch kein Code. Neu: Dreadnought-Endzustand (Entscheidungen 10 und 11).    | 28.12.2026 |
| P1b   | Ork-Bilder                                                                                     | in Arbeit (parallel), nur 3 Teil-1-Vorlagen vorhanden (Rotzling, Klaufinga, Kloppa)              | 28.12.2026 |
| P1c   | Mensch-Bilder                                                                                  | Vorlagen vorhanden, Rangreihe neu erstellt (Namen prüfen), Grundkörper-Blatt mit Bionik erstellt | 28.12.2026 |
| P2    | Integration                                                                                    | ausstehend                                                                                       |            |
| P3    | Prüfung                                                                                        | ausstehend                                                                                       |            |
| P4    | Lieferung nach prototyp/                                                                       | ausstehend, braucht Freigabe                                                                     |            |


## P0: umgesetzt (index.html)

- Commit cc903a1: Ork-Texte als NAMEN\_ORK, Ränge Ork 4 und 5 nach Plan (Big Boy, Boss), FRAKTIONEN, NAMEN\_MENSCH (Ränge Rekrut bis Lord-Kommandant, Ressource Stahl), TEXTE je Fraktion, fraktionSetzen() beim Start, Fraktionswahl beim Erststart.
- Commit aa630b1: Anzeigename Mensch "Imperiale Wacht", XP-Schwellen Mensch wie Ork, Fraktionswahl ohne Abbruch (Escape nur im Dev), Lehrgang beim Erststart Pflicht. Überspringen und Abbruch im Lehrkampf nur im Dev (VORSCHAU). Replay über Mehr bleibt abbrechbar.
- Commit 2ba6ab4: Startfrage "Wer bist du?" mit Auswahl Menschen (gesperrt, ohne Zusatz) und Orks, Menschen zuerst.
- Neu anfangen: keine Fraktionswahl, nur beim Erststart.
- Prüfung: Syntaxcheck bestanden. Kein Test im Browser.

## Entscheidungen

1. Name Mensch: Imperiale Wacht (bestätigt). Anzeige in der Auswahl: Menschen.
2. XP-Schwellen Mensch: wie Ork (bestätigt).
3. Fraktionswahl nur beim Erststart (bestätigt).
4. Lehrgang ist Pflicht. Ausnahme: Dev-Version (bestätigt).
5. Beschriftung gesperrter Mensch-Option: ohne Zusatz (bestätigt).
6. Pakete P1a, P1b, P1c laufen parallel (bestätigt).
7. Mensch-Ränge: Rekrut, Gardist, Veteran, Sergeant, Hauptmann, Lord-Kommandant (bestätigt). Schreibweise prüfen: "Sergeant", nicht "Sergent".
8. Ork-Ränge: Rotzling, Klaufinga, Kloppa, Big Boy, Boss, Da Ganz Große (bestätigt).
9. Rüstung und Körperteile sind getrennte Ebenen. Rüstungen unterscheiden sich pro Figur, weil es ein Inventar gibt. Verlorene Körperteile werden durch Ersatz oder Bionik ersetzt. Dieses Prinzip gilt für alle Figuren (bestätigt).
10. Dreadnought als seltener Endzustand in Teil 1 (bestätigt, ändert Abschnitt 1 und 2 des Plans): Wer Arme, Augen und Beine verloren und alle durch Ersatz oder Bionik ersetzt hat und danach eine neue schwere Wunde erleidet, kann sich für den Dreadnought entscheiden. Damit beginnt Teil 2. Die Mech-Bilder aus Abschnitt 2 des Plans gelten daher auch als Teil-1-Endzustand für Menschen.
11. Verzicht auf den Dreadnought: Der Spieler stirbt (bestätigt).

## Offen

1. Mensch-Vorlagen mit korrekter Schreibweise prüfen (Bildgenerator, Entscheidung 7).
2. Commit direkt auf main. Bei Wunsch nach Arbeitsbranch in den nächsten Paketen umstellen.

## Protokoll

- 28.12.2026: PLAN.md angelegt (ecd9004). SHA vorher 4fd4a893b6673cdbc926b750b02fe976d80fc083.
- 28.12.2026: P0 auf main committed (cc903a1). SHA vorher ecd9004.
- 28.12.2026: PLAN.md mit P0-Stand (4df73eb). SHA vorher cc903a1.
- 28.12.2026: P0-Nachtrag mit Entscheidungen (aa630b1). SHA vorher 4df73eb.
- 28.12.2026: PLAN.md mit Entscheidungen (647e64e). SHA vorher 4df73eb.
- 28.12.2026: Startfrage umbenannt (2ba6ab4). SHA vorher 647e64e.
- 28.12.2026: PLAN.md mit Startfrage (76a69c2). SHA vorher 647e64e.
- 28.12.2026: P1-Start festgelegt: parallel (036ddf4). SHA vorher 76a69c2.
- 28.12.2026: Designregel Ebenen und Dreadnought-Endzustand festgehalten (f8ec6eb). SHA vorher 036ddf4.
- 28.12.2026: Verzicht auf Dreadnought bedeutet Tod festgelegt. SHA vorher f8ec6eb.