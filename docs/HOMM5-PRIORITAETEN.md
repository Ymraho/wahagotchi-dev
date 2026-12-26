# Krawallgotchi – HoMM-V-Umsetzung: Prioritäten und Abnahme

## Auftrag

Im Dev-Spiel eine eigenständige, grimdark geprägte Strategieebene aufbauen: Stadtverwaltung und Stadt-Overlay neu ordnen, die Weltkugel in das Spiel integrieren, Eroberung und Märsche darauf abbilden, taktische Feld- und Belagerungskämpfe einführen sowie Clan-/Stadtfarben und unterscheidbare Einheitenformen unterstützen.

HoMM V ist die Referenz für Spielgefühl und Systemstruktur. Keine Originalgrafiken, geschützten Texte oder kopierten Implementierungen übernehmen.

## Reihenfolge

### P0 – Bestand sichern und Grundlagen dokumentieren

- Vor jeder Codeänderung Branch, Einstiegspunkt, vorhandene Stadt-/Kartenlogik, Spielstandformat und Offline-Cache prüfen.
- Zielbild, Abnahmekriterien, technische Alternativen und Risiken dokumentieren.
- Nur im Feature-Branch `feature/homm5-city-world-combat` des Repos `ymraho/wahagotchi-dev` arbeiten. `main` und das Live-Repo bleiben unangetastet.
- Rückweg/Backup und Regressionstests für bestehende Spielstände festlegen.

**Abnahme:** Der Branch ist getrennt; die aktuelle Version ist dokumentiert; es gibt einen getesteten Weg, bestehende Stände zu erhalten und zurückzuspielen.

### P1 – Gemeinsames Datenmodell für Clan, Stadt, Welt und Einheiten

- Clan-/Stadtfarbe als eigene Identität speichern; die bisherige Kreaturenbemalung nicht dafür umdeuten.
- Bei der Stadtgründung Farben aus einer kontrastreichen, grimdark-tauglichen Palette auswählbar machen; Vorschau auf Stadtzeichen, Einheitensymbolen und Weltkarte zeigen.
- Die vorhandenen fünf Truppentypen erhalten eigene, erweiterbare visuelle Formen/Rollen. Große Zahlen bleiben als Stapel mit sichtbarer Anzahl darstellbar; keine willkürliche Gesamtobergrenze einführen.
- Weltzustand (z. B. Hauptstadt, Besitz, Truppen, Märsche, laufende Schlacht) versioniert und strikt validiert im Spielstand halten. Export/Import, Prüfsumme, Migration und Wiederherstellung einschließen.

**Abnahme:** Farbe und Weltzustand überleben Neuladen sowie Export/Import; ältere Spielstände bleiben ladbar; fehlerhafte neue Daten werden sicher zurückgewiesen; keine vorhandene Kreaturenfarbe oder Stadtressource geht verloren.

### P2 – Weltkugel und strategische Weltkarte

- Den vorhandenen eigenständigen Globus-Prototyp als Ausgangsbasis prüfen und in die Dev-App integrieren, statt seine Darstellung neu zu erfinden.
- Landformen offline verfügbar halten; keine zur Laufzeit nötigen externen Kartendienste.
- Länder einzeln auswählbar und eroberbar machen. Besitz, Gegner, Hauptstadt, Einheitenfarbe und Stadtzeichen müssen auf der Karte klar unterscheidbar sein.
- Truppenbewegungen auf der Karte visualisieren und eine nachvollziehbare Ankunftszeit anzeigen.
- Übergang von der Karte in eine Schlacht und zurück ohne Verlust des Spielzustands.

**Abnahme:** Globus funktioniert im Offline-Modus, lässt sich per Maus und Touch bedienen, zeigt Farbe/Besitz korrekt und erhält Eroberung sowie laufende Märsche nach Reload und Export/Import.

### P3 – Stadtverwaltung und neues Stadt-Overlay

- Das bestehende Stadt-Overlay vollständig durch eine klare Verwaltungsansicht ersetzen: Stadtbild, Ressourcen, Garnison, Baufortschritt und Navigation sind sichtbar und per Tastatur/Touch bedienbar.
- Gebäude und Freischaltungen als grafischen, verständlichen Bau-/Freischaltbaum anordnen; Voraussetzungen, Kosten, Dauer und Effekte beim Auswählen zeigen.
- Bestehende Gebäude, Ressourcen, Bauzeiten und Armee-Regeln zunächst erhalten, sofern keine ausdrücklich dokumentierte Designentscheidung eine Regel ändert.
- Stadtwachstum an den erreichten Fortschritt koppeln; die gewählte Clanfarbe im Stadtsymbol wiederverwenden.

**Abnahme:** Alle bestehenden Stadtaktionen sind weiter erreichbar; Bauvoraussetzungen und Kosten stimmen mit der Spiellogik überein; aktive Bauaufträge bleiben nach Reload korrekt; keine unlesbaren oder außerhalb des Bildschirms liegenden Steuerelemente.

### P4 – Gemeinsamer taktischer Kampf für Welt und Belagerung

- Das bestehende 3-Fronten-/Stärkevergleichsmodell nicht als taktischen Kampf weiterverwenden.
- Ein zugbasiertes Rasterkampf-System mit Initiative, Bewegung, Angriff, Verteidigung/Warten und klarer Aktionsrückmeldung entwickeln. Gelände und Belagerungselemente erweitern dieselben Grundregeln.
- Einheitenwerte datengetrieben führen: Angriff, Verteidigung, Schaden, Lebenspunkte, Bewegung und Initiative. Fernkampf erhält Reichweite und begrenzte Munition.
- Manuelle und automatische Schlachtauflösung anbieten; Automatik nutzt dieselbe Regel-Engine.
- Jede Einheit wird als Stapel mit eigener Form, Rolle und Anzahl dargestellt. Kampfergebnisse, Verluste und Rückkehr in Welt/Stadt speichern.

**Abnahme:** Eine manuelle Feldschlacht ist vollständig spielbar; eine automatische Schlacht nutzt dieselben Regeln; Mauern/Tor/Belagerung verändern Bewegung oder Angriffe, ohne ein separates inkompatibles Kampfsystem zu erzeugen; Verluste werden korrekt gebucht; große Stapel bleiben performant.

### P5 – Integration, Offline-Prüfung und visuelle Qualität

- Desktop, schmale Mobilansicht, Touch, Tastatur, reduzierte Bewegung und Dialog-Fokus testen.
- Service-Worker-Cache und Versionswechsel für alle neuen Dateien aktualisieren; Offline-Start und Updatepfad prüfen.
- Save-Migration von repräsentativen alten Versionen, Export/Import, aktive Bauaufträge, laufende Märsche und Schlachtwiederaufnahme testen.
- Grimdark-Look, Lesbarkeit, Kontrast, Überläufe und Performance auf tatsächlichen Screenshots prüfen.
- Changelog mit geänderten Dateien, Entscheidungen, Tests und offenen Punkten laufend pflegen.

**Abnahme:** Keine Regression in den bisherigen Kernaktionen; Offline-Nutzung funktioniert; Speicherstände migrieren sicher; Prüfschritte und Einschränkungen sind dokumentiert.

## Technische Entscheidung und Alternativen

- **Bevorzugt:** Bestehenden Offline-PWA-Kern erhalten und neue Welt-/Kampfsysteme in klar abgegrenzten Dateien ergänzen. Das reduziert das Risiko eines Komplettumbaus der großen bestehenden Einstiegspunktdatei und erleichtert Tests.
- **Nicht bevorzugt:** Die bestehende App vollständig neu schreiben oder Welt-, Kampf- und Stadtregeln unkontrolliert in einen neuen Monolithen kopieren. Das erhöht Save-, Offline- und Regressionsrisiken.
- **Globus:** Den vorhandenen Canvas-Prototyp weiterverwenden und sauber an das Hauptspiel anbinden. Vor dem Einbau Darstellung, Daten und Lizenzhinweise prüfen; keine externen Laufzeit-Abhängigkeiten hinzufügen.
- **Weltzustand:** Er muss Teil des versionierten, exportierbaren Spielstands sein. Separate Browser-Speicherung ist höchstens Cache, nie die einzige Quelle.
- **Kampf:** Eine reine Auto-Auflösung plus taktische Animation ist kein Ersatz für die gewünschte zugbasierte Interaktion. Die Auto-Option muss dieselbe taktische Engine bedienen.

## Offene Balancing-Entscheidungen

Für den ersten spielbaren Prototyp dürfen vorläufige Werte genutzt werden, müssen aber als Balance-Platzhalter dokumentiert sein. Vor einer größeren Kampagnenbalance sind insbesondere Einheitennamen/-rollen, exakte Zahlenwerte, Fähigkeiten, Moral/Glück und Belagerungsschaden erneut abzustimmen. Keine dieser offenen Fragen darf stillschweigend als endgültige Nutzerentscheidung ausgegeben werden.
