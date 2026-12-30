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
| P1a   | Menschen-Logik                                                                                 | Teilweise: Aufgabendaten auf main (1cb370b, korrigiert), Set-Boni angeglichen (26e680d). Verdrahtung Menü (offen, braucht eigenen Schritt und Browsertest), Glaube/Stahl, Inventar und Dreadnought offen. | 28.12.2026 |
| P1b   | Ork-Bilder                                                                                     | in Arbeit (parallel), nur 3 Teil-1-Vorlagen vorhanden (Rotzling, Klaufinga, Kloppa)              | 28.12.2026 |
| P1c   | Mensch-Bilder                                                                                  | Vorlagen vorhanden, Rangreihe neu erstellt (Namen prüfen), Grundkörper-Blatt mit Bionik erstellt | 28.12.2026 |
| P2    | Integration                                                                                    | ausstehend                                                                                       |            |
| P3    | Prüfung | Teilweise: Dev-Testhilfe fertig; Browser-QA und vollständige Abnahme offen | 30.12.2026 |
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

## Entscheidungen Menschen (28.12.2026, bestätigt)

34. Helm und Stiefel der Mensch-Startausrüstung sind Taschenplätze (ablegbar, ohne Wirkung am Körper). Nutzer bestätigt, 28.12.2026. Entscheidung 18 bleibt sonst gültig.
35. Set-Boni 6/14/22/30/45 (Entscheidung 27) im Code umgesetzt: SET_BONUS = [0, 0, 6, 14, 22, 30, 45], Commit 26e680d.

13. Mensch im Dev wählbar (bestätigt). Im Live-Stand bleibt er gesperrt.
14. Stahl: Mit Stahl baut man in der Werkstatt neue Ausrüstung und Körperersatz (Ersatzteile).
15. Startausrüstung: Der Mensch startet mit einer kompletten Ausrüstung, damit er nicht nackt ist. Die Rekruten-Ausrüstung ist die Standardausrüstung und bietet keine Vorteile.
16. Glaube: Beim Menschen baut sich Glaube deutlich langsamer auf als beim Ork. Glaube wird für den Aufstieg erforderlich.
17. Kein Aufstiegskampf beim Menschen. Das Wording wird so angepasst, dass der Aufstieg Sinn ergibt: Der Mensch wird vom Vorgesetzten ausgebildet bzw. persönlich trainiert.

18. Startausrüstung Mensch (bestätigt): Waffe Gewehr, Panzer Weste, Kopf Helm, Beine Stiefel, Krempel leer. Alles Rekruten-Stufe ohne Boni.
19. Glaube-Schwelle je Rang (bestätigt): Gardist ab 30, Veteran ab 50, Sergeant ab 60, Hauptmann ab 80, Lord-Kommandant ab 90.
20. Training (bestätigt): Knopf „Training“, Vorgesetzter „Ausbilder“. Meldung bei genug Glauben: „Dein Ausbilder sieht Fortschritt. Befördert!“
21. Trainingskampf (Nutzer, zu klären): Vor der Beförderung muss der Mensch einen Trainingskampf mit dem Vorgesetzten bestehen. Dann übernimmt er die neue Position. Das ersetzt nicht den Verzicht auf den Aufstiegskampf aus Entscheidung 17, sondern ist eine Übung. Offen: Was passiert bei Niederlage (Wiederholung, Glaubensverlust, Wartezeit)?
22. Ork-Kämpfe (offen, gemeinsam gegenprüfen): Die Kampfmechanik der Orks wird vor der Umsetzung der Menschen-Kämpfe gemeinsam mit dem Nutzer geprüft. Bis dahin keine Änderung an Ork-Kämpfen.

23. Wartezeit nach verlorenem Trainingskampf (bestätigt, Dauer offen). Die Wartezeit läuft auch, wenn der Spieler weg ist.
24. Ork-Aufstieg (Vorschlag, offen): Zusätzlich zu den XP braucht der Ork genug Glaube und Wut (im Spiel „Radau“). Das ist eine zusätzliche Hürde, bis zur Gegenprüfung ohne Code-Änderung.

25. Früher Tod (bestätigt, Option a): Rang 0 stirbt schon bei 2 verlorenen Körperteilen. Das wird im Code umgesetzt, wenn die Gegenprüfung steht.
26. Wording bei Müllberg, Rostgrube und Großer Krach: Option b (höheres Schwer-Risiko auf dem Müllberg in Rang 0) ändert keine Texte. Option c würde den Einstieg und den Lehrgang („Müllberg“) ändern. Empfehlung: b.
27. Set-Boni (bestätigt, Vorschlag im Entwurf unter docs/entwurf-ruestung-anlegen.md): 2 Teile 6, 3 Teile 14, 4 Teile 22, 5 Teile 30, 6 Teile 45. Zahlen noch vorläufig.
28. Rüstung anlegen (Entwurf, docs/entwurf-ruestung-anlegen.md). Mensch-Rüstungsbilder werden übernommen.
29. Trainingskampf = Aufstiegskampf (bestätigt). Mechanik gleich, nur das Wording ist „Training“. Entscheidung 17 („kein Aufstiegskampf“) wird damit zurückgenommen.
30. Kampfsystem (Orks und Menschen) wird gemeinsam überarbeitet. Bis dahin keine Änderung daran. Das ist ein eigener Schritt, bevor die Menschen-Kämpfe umgesetzt werden.

31. Option B (bestätigt): Schwer-Risiko auf Müllberg (Ork) und Patrouille (Mensch) steigt von 15 auf 25 Prozent. Gilt für beide Fraktionen gleich. Simulation (vereinfacht): Median etwa 26 Touren, rund 13 Stunden, bis zum Tod in Rang 0 mit Option a.
32. Aufgaben nach Stufe freischalten (bestätigt). Ork: Rotzling nur Müllberg, Klaufinga zusätzlich Rostgrube, Kloppa zusätzlich Große Krach. Mensch: Rekrut nur Beten, Versorgungsgang, Patrouille. Gardist zusätzlich Bergung. Ab Veteran zusätzlich Befreiungsschlag.

33. Gesperrte Aufgaben (bestätigt): Sie werden ausgegraut angezeigt. Antippen zeigt den Grund.
   - Ork: „Zu schwach - werd ersma stärka!“
   - Mensch: „Zu unerfahren - beweise deinen Glauben!“

Offen (Zahlen und Begriffe, nicht im Code festlegen):
- Aufbaurate von Glauben beim Menschen (Wert je Stunde und je Sieg).
- Glaube-Schwelle für den Aufstieg je Rang.
- Inhalt der Startausrüstung (welche Teile, welche Werte).
- Name und Text des Vorgesetzten und des Trainings (Wording-Skill, Fraktion Mensch).
- Ob beim Menschen das Rangduell (Ork-Mechanik) ganz entfällt. Vorschlag: ja, ersetzt durch Training.

## P1a: Aufgaben (Daten, bestätigt, Commit 81cc26e)

Werte wie bei den Orks. Quelle im Code: MENSCH_AUFGABEN.

- Beten: sofort, +10 Glauben, 0 Energie (neu).
- Versorgungsgang: 5 min, Energie 5, Verbrauch 2, kein Risiko, 1 bis 2 Rationen oder Stahl (neu).
- Patrouille: wie Müllberg. 30 min, Energie 20, Verbrauch 10, Risiko 20 %, Drop 25 %.
- Bergung: wie Rostgrube. 2 h, Energie 30, Verbrauch 18, Risiko 40 %, Stahl 3 bis 5, Verbündete 20 %.
- Befreiungsschlag: wie Große Krach. 8 h, Energie 45, Verbrauch 30, Risiko 60 %, Sieg 55 %, +20 Glauben bei Sieg.
- Schlafen: unverändert, Energie-Regeneration gilt für beide Fraktionen.

Entscheidung 12: Mensch-Werte und Schlafen bestätigt (28.12.2026).

## Bewertungsraster (Tätigkeiten und Features)

Gilt für jede Tätigkeit, Ork und Mensch gleich. Bewertung je Kriterium 1 bis 5.

- Zeitkosten: Dauer bis zum Ertrag.
- Energiekosten: Verbrauch und Erholung.
- Ertrag: Bedeutung für den nächsten Schritt.
- Risiko: Verletzung, Tod, Verlust.
- Frequenz: wie oft am Tag möglich.
- Entscheidung: echte Wahl oder offensichtlich.
- Rückmeldung: sofort sichtbar, was passiert ist.
- Leerlauf: Zeit ohne Entscheidung.
- Frustrationsrisiko: Stecken bleiben, und erklärt das Spiel warum.
- Stimmigkeit: Lohn passt zu Einsatz und Fraktion.
- Dominanz: Schlägt die Tätigkeit alle anderen pro Stunde? Dann Problem.

Prüfung: Simulation je Tätigkeit und Fraktion, zusätzlich Playtest mit zwei bis drei Personen je Fraktion.

## Befunde (28.12.2026, Simulation vereinfacht, Regeln aus dem Code)

- Früher Tod ist zu selten. Rang 0 ohne Ausrüstung auf Müllberg: Median etwa 69 Touren, also rund 35 Stunden Tourzeit. Das passt nicht zum Ahnen-System. Auf Rostgrube und Große Krach ist der Tod früher (Median 14 und 7 Touren), aber auf Müllberg fast nie.
- Set-Boni sind ungleich: Der Bonus bei 2 und 3 gleichen Teilen ist identisch (6), ebenso bei 4 und 5 (14). Drei Teile lohnen also nicht.
- Teil 1 fehlt noch: Mensch-Gegenstände und Set-Namen, Stahl-Rezepte für Werkstatt und Ersatz, Training-Kampf-Logik, Dreadnought-Ablauf, Mensch-Erfolge, Ork-Bilder Big Boy bis Da Ganz Große.

Offen zur Entscheidung: Wie früh soll der Tod kommen? Optionen: (a) Rang 0 stirbt schon bei 2 verlorenen Teilen, (b) Müllberg hat höheres Schwer-Risiko in Rang 0, (c) Ahnen-Einstieg über Rostgrube statt Müllberg.

## Offen

1. Mensch-Rangnamen: erledigt, vom Nutzer bestätigt (Entscheidung 7).
2. Commit direkt auf main. Bei Wunsch nach Arbeitsbranch in den nächsten Paketen umstellen.
3. Mensch im Dev wählbar? Offen. Vorschlag: nur in der Vorschau (VORSCHAU), Live bleibt gesperrt.

## Protokoll

- 28.12.2026: Set-Boni im Code angeglichen (26e680d, Basis Blob f3c6cd5, Stand 1cb370b). Syntaxcheck bestanden, nicht im Browser getestet.
- 28.12.2026: Entscheidung 34 (Helm und Stiefel als Taschenplatz) bestätigt. PLAN-Korrektur: P1a-Aufgabendaten auf 1cb370b statt 81cc26e. SHA vorher 54cf2e044d0420746c5134fc40f167b5abbf409b (geprüft).
- 28.12.2026: Entscheidung 33 (gesperrte Aufgaben ausgegraut mit Grund).
- 28.12.2026: Entscheidungen 31 und 32 (Option B für beide Seiten, Freischaltung nach Stufe).
- 28.12.2026: Entscheidungen 25 bis 30 (früher Tod, Wording, Set-Boni, Rüstungsentwurf, Trainingskampf, Kampfsystem offen).
- 28.12.2026: Entscheidungen 18 bis 22 (Startausrüstung, Glaube-Schwellen, Training, Trainingskampf, Ork-Kämpfe zur Gegenprüfung).
- 28.12.2026: Entscheidungen 13 bis 17 zu Menschen festgehalten (Dev-Wahl, Stahl, Startausrüstung, Glaube, Training statt Aufstiegskampf).

- 28.12.2026: P1a-Aufgabendaten auf main (81cc26e). SHA vorher ed62b7adcae7f2ab31b2b3c411cba94c10192005 (geprüft). Direkter Commit auf main, Begründung in der Commit-Nachricht.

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
## Kampf-Konzept (28.12.2026, Entwurf, Nutzer bestätigt Punkte)

Gilt spiegelbildlich für Mensch und Ork (Mensch gegen Ork, Ork gegen Mensch).

- Auslöser: Jedes Abenteuer, das nicht sicher ist, kann in einen Kampf münden. Die Szene folgt dem Konzeptbild (Pixel, Palette je Fraktion, Lebensbalken, Knöpfe).
- Verlust: Wer verliert, riskiert schwere Wunden, also Verlust von Gliedmaßen (Chance wie bisher, bestätigt).
- Gewinn: Beute (Loot).
- Ankündigung: Vor jedem Angriff zeigt die Figur die Vorbereitung. Nahkampf: Waffe ausholen. Fernkampf: Waffe anlegen. Daran erkennt man den richtigen Moment zum Ausweichen.
- Timing: Die Fenster variieren, damit es spannend bleibt. Niedrige Ränge haben mehr Zeit. Die genauen Werte sind offen.
- Ausweichen: Immer möglich (bestätigt).
- Verzögerung: Zu frühes oder zu spätes Ausweichen führt zu Treffer und Schaden. Eine Verzögerung zeigt die Konsequenz.
- Aufstieg (Mensch): Kampf wie bei den Orks gegen den höheren Rang. Beim Menschen ist der höhere Rang der Ausbilder bzw. Vorgesetzte. Das ersetzt die frühere Festlegung „Training“ als Wording, nicht die Mechanik (Entscheidung 29 bleibt gültig).
- Niederlage: Wie gehabt Chance auf schwere Wunden mit Verlust von Gliedmaßen.

Offen:
- Konkrete Länge der Angriffsfenster je Rang (Zahlen).
- Ob Ausweichen Energie oder Glück kostet. Vorschlag: nichts kosten, nur Timing (offen).
- Wartezeit nach verlorenem Training (Dauer offen, Entscheidung 23).
- Glaube-Zahlenwert für die Siegchance (offen).

## Startwerte Kampf (28.12.2026, Nutzer: vorerst so übernehmen, beim Test nachjustieren)

Jeder Angriff: Vorbereitung (Ausholen oder Anlegen), dann Ausweichfenster, dann Einschlag. Ausweichen kostet nichts. Zu früh oder zu spät heißt Treffer (eine Wunde).

| Rang | Vorbereitung (s) | Ausweichfenster (s) | Pause bis nächster Angriff (s) |
|---|---|---|---|
| 0 Rekrut / Rotzling | 2,4 | 0,9 | 1,5 |
| 1 Gardist / Klaufinga | 2,0 | 0,7 | 1,2 |
| 2 Veteran / Kloppa | 1,6 | 0,55 | 1,0 |
| 3 Sergeant / Big Boy | 1,3 | 0,45 | 0,8 |
| 4 Hauptmann / Boss | 1,0 | 0,35 | 0,6 |
| 5 Lord-Kommandant / Da Ganz Große | 0,8 | 0,3 | 0,5 |

- Variation: ±20 % je Angriff, nie unter 0,25 s.
- Glaube-Bonus auf die Siegchance: +1 % je 5 Glaube, maximal +10 %.
- Wartezeit nach verlorenem Training (Mensch): 2 Stunden ab Gardist, +1 Stunde je Rang, maximal 6 Stunden. Rekrut ohne Wartezeit.
- Begriffe: Mensch „Training“ beim Ausbilder, Ork „Rangduell“ beim alten Boss. Gleiche Mechanik, unterschiedliches Wording.

Offen: Feinabstimmung nach Test (Stufen zu schwer?). Die Zahlen sind bestätigt als Startwerte, nicht als Endwerte.

## Grafik-Basis und Zustände Mensch (28.12.2026, bestätigt)

- Basis Menschen-Einheiten: mensch-raenge-korrigiert.png (Rangnamen bestätigt). Nicht mehr mensch-stufenreihe-v3-chapter-master.png (andere Namen und Ränge).
- Korrektur offen: Auf der Basis steht „SERGENT“. Richtig ist „Sergeant“. Bild vor Verwendung korrigieren.
- Rekrut bekommt ein Gewehr dazu. Startausrüstung bleibt: Gewehr, Weste, Helm, Stiefel.
- Zustände (Nah- und Fernkampf): Kampfhaltung (Waffe bereit; Fern: Gewehr locker im Anschlag), Ankündigung (Nah: Ausholen über die Schulter; Fern: Gewehr an die Schulter ziehen, Kopf zielt), Angriff (Nah: Schlag; Fern: Schuss mit Mündungsblitz), Treffer, Ausweichen (in die Knie, ducken oder Deckung hinter Barrikade), Sieg, Niederlage.
- Schaden: bestimmt durch die Waffe. Eingehender Schaden wird durch die Rüstung verringert.
- Konsistenz: Pose aus freigestellter Basisfigur je Rang, pixelgenau aus Schichten (Körper, Rüstung, Waffe), danach Prüfung gegen Palette, Raster und Silhouette.

## 30.12.2026 | P2 Interface
Geprüfter Ausgangsstand main: 8954bdc23e1ab2210d77591bb9bf03f2274bf820 (existiert). Ziel: Werkstatt-Ansicht im Hauptspiel, acht echte Körperfelder, vier Inventarseiten, keine Demo-Daten. Bestehende Aktionen und Speicherformat behalten. P3 offen.
30.12.2026: Direkt vor Code-Integration: 998cac80734ab462ebabcaa4193abc9e2d429997 (main, Existenz geprüft).

30.12.2026 | P2 Teilintegration 0.20.0-dev, vor Protokoll: e01525bfc48299b554f624176d3c8a64118a4d07 (main, existiert). Startansicht, Inventarliste und Scan mit Kontrastregler statt Testlink. Spielrenderer und Speicherformat 11 unverändert. P0/P1 unverändert, P3 offen, P4 nicht freigegeben. Revert nur per Commit.

|Prüfpunkt|Gerät|Ergebnis|Notiz|
|---|---|---|---|
|Syntax, Regeln, Speicherformat|Node|bestanden|Regeln und Format bytegleich; sechs Ork-Teststände: Kloppen, Mampfen, Klauen, Abenteuer mit Rangsperren, Ausrüstung, Ersatz, Speichern und Einlesen|
|Inventar|DOM-Ersatz|bestanden|20 Feldzuordnungen, Statuswerte, Scan nur bei Körper|
|Pages, Touch, Konsole, Layout, Neuladen|320/375/Querformat/1280, Safari|nicht geprüft|Build 106 ausstehend, kein Browser; reduzierte Bewegung offen|
|Durchspieltest und Passform|beide Fraktionen, alle Ränge und Posen|nicht geprüft|Mensch weiterhin gesperrt, keine neuen Sprites. Keine visuelle Abnahme.|

30.12.2026: Pages-Build für 0.20.0-dev (e01525bf) und Dokumentation (f8f60110) blieb in der Warteschlange hängen bzw. wurde abgebrochen. Neuer Anstoß per Dokumentations-Commit. Vorher geprüft: f8f601101d1e5c0f2b4ae4904af743da0e8ebaee.

## 30.12.2026 | P2: Werkstatt-Pfad und Modell-Platzhalter
Vor jeder Änderung geprüft: `main` = `42aded8aaa6bef8f3a4dc538cd2cd1e0ae82cc3d` (Commit existiert). Ausgangsdateien: `index.html` Blob `51838fe9a2b637c0c8a080469108df1b431fbaee`; `werkstatt/index.html` Blob `b1630a9aeeadecb504b5bf852b5c6fe414526075`.

Zielbild und Abnahmekriterien vor Umsetzung:
- Die integrierte Werkstatt bleibt die Standardansicht unter `/`; bestehender Spiellrenderer, Spielregeln und Speicherformat bleiben unverändert.
- `/werkstatt/` zeigt keine eigenständige Demo mit Testwerten mehr, sondern führt in die echte Spielansicht zurück.
- Die Ork-Ränge verwenden weiterhin den vorhandenen Spielrenderer. Die gesperrte Menschenfraktion bleibt gesperrt; ihre Auswahl kennzeichnet fehlende Figuren ausdrücklich als Platzhalter und schaltet keine Spielmechanik frei.
- Syntaxprüfung und statische Prüfung auf unveränderte Spielregeln/Speicherformat bestehen.
- Pages-Auslieferung, Browserdarstellung, Touch, Neuladen und vollständige Passform bleiben bis zum echten Browserlauf offen; kein Lieferstatus behaupten, bevor die Seite geprüft ist.

Status vor Umsetzung: geplant, P2 in Arbeit; P3 offen; P4 nicht freigegeben.

30.12.2026, 17:03 UTC: Ausgangsstand vor Platzhalter-Änderung erneut geprüft: `main` = `31f394ad4e7a2e46e757a5f8fbabdad6435fb3db` (existiert). `index.html` weiterhin Blob `51838fe9a2b637c0c8a080469108df1b431fbaee`; `PLAN.md` Blob `85bcfb03a74fbf3acac16680f36c7abb643ce6e1`. Pages-Lauf 108 abgebrochen, Lauf 109 für `31f394ad` queued. Platzhalter-Diff lokal syntaktisch geprüft; Root-Datei noch nicht geändert. P2 in Arbeit, P3 offen, P4 nicht freigegeben.

30.12.2026, 17:04 UTC: Platzhalter in `index.html` committed (`40f3365b2ccd725d8dfffd42ba6fd97dc2d22822`, Blob `3481678d9b5bd6e941338f494f19994052bb65b2`). Nur Markup und responsives CSS für den ausdrücklich als Platzhalter gekennzeichneten, weiter gesperrten Menschen-Eintrag ergänzt. Node-JavaScript-Syntax und CSS-Parsing bestanden; lokaler Diff enthält nur diesen Platzhalter. Keine Spielregeln oder Speicherlogik geändert. Pages-Läufe 109 und 110 abgebrochen; Lauf 111 für `40f3365b` queued. Browser-/Pages-Prüfung offen; P2 in Arbeit, P3 offen, P4 nicht freigegeben.

30.12.2026, 17:05 UTC: Vor `/werkstatt/`-Bereinigung geprüft: `main` = `fd9fc93069948f6f34e2805bb82ac7d7ee2f503a` (existiert); Demo-Datei Blob `b1630a9aeeadecb504b5bf852b5c6fe414526075`. Pages-Lauf 112 (Commit `fd9fc930`) pending. Die Demo wird nach dem Plan-Commit durch eine barrierearme relative Weiterleitung auf `../` ersetzt; keine Testwerte bleiben im Pfad. Browser-/Pages-Prüfung bleibt offen.

30.12.2026, 17:14 UTC: `/werkstatt/`-Demo durch Weiterleitung auf `../` ersetzt (Commit `7cc22947f99aadb7d4dc0301aabdfff82bd7e3df`, Blob `2e2625d0080c51ee2c5204c3889840135ab19e23`). Enthält Meta-Refresh, JavaScript-Weiterleitung und sichtbaren Link als Rückfall. Remote-Dateiinhalt und Blob geprüft. Pages-Läufe 112 und 113 abgebrochen; Lauf 114 für `7cc22947` queued. Noch kein Nachweis der Auslieferung oder echter Browserprüfung; P2 in Arbeit, P3 offen, P4 nicht freigegeben.

30.12.2026, 17:15 UTC: Hosted-Abruf geprüft: Root-URL antwortet, belegt aber nicht, dass der neue Platzhalter ausgeliefert wird; `/werkstatt/` antwortet mit HTTP 404. Pages-Lauf 114 abgebrochen; Lauf 115 für Dokumentations-Commit `77bd104cbb9605198ae0d04bd5996cafd6dc6608` queued. Pages-Auslieferung, Browserprüfung, Touch, Neuladen und Passform ausdrücklich offen.


## 30.12.2026 | Dev-Testhilfe: Rüstung und Körperersatz

Vor der Codeänderung geprüft: `main` = `3f2ee50168ef34cdaaef89ae771a6be0dd2af9fe` (Commit existiert). Ausgangsdateien: `PLAN.md` Blob `94cfd0889a68f45cb34ee7e3fc7f9bfe5095df22`; `index.html` Blob `3481678d9b5bd6e941338f494f19994052bb65b2`.

Ziel: ausschließlich in der Dev-Vorschau eine Aktion im Dialog „Mehr“, die alle 48 Rüstungsarten in höchster Seltenheit bereitstellt und alle acht Körper-Slots auf Ersatzstufe 5 setzt. Körperersatz hat kein separates Tascheninventar; die acht Werte liegen direkt in `st.koerper`. Testmodus und Testaktionen werden zusätzlich an `VORSCHAU` gebunden. Der isolierte Test-Spielstand bleibt bestehen; Regeln und Speicherformat werden nicht geändert.

Status vor Umsetzung: geplant, P3-Testhilfe; vollständige P3-Abnahme und Browser-QA offen; P4 nicht freigegeben. Keine offenen Planentscheidungen werden im Code vorweggenommen.


## 30.12.2026 | Dev-Testhilfe: umgesetzt

Vor der Codeänderung geprüft: `main` = `b0d258b0509c60b1d38bc7b044a284f724d65034` (Commit existiert); `PLAN.md` Blob `72023fcb921a42643226fbbb6ce9b68effa37517`; `index.html` Blob `3481678d9b5bd6e941338f494f19994052bb65b2`.

`index.html` auf `main` committed: `a69db25b4b03ac34813c53042f6001346ad2c8cb`, Blob `4dbb30e447235590b791e7c060ce1a4d57fcc441`. Die Mehr-Aktion stellt die aktuellen Rüstungsarten datengetrieben jeweils in höchster Seltenheit bereit und setzt alle Körper-Slots auf die höchste definierte Ersatzstufe. Vorhandene Ausrüstungsplätze bleiben angelegt. Testmodus und Testaktionen sind an `VORSCHAU` gebunden; außerhalb der Vorschau wird auch der Einstieg nicht angezeigt. Spielregeln und Speicherformat blieben unverändert.

Prüfung: Node-Syntaxprüfung bestanden; isolierter Verhaltenstest bestanden (Vorschau-Sperre, Rüstungsarten und Höchststufe, Körper-Slots, Speichern/Aktualisieren). Der Service Worker lädt zuerst ohne Cache aus dem Netz. Echter Browser-/Touch-/Handytest war mangels Browser/Playwright hier nicht möglich. P3-Abnahme bleibt offen; P4 nicht freigegeben. Live-Repo unberührt, kein Push nach `prototyp/`.
