# Arbeitsregeln für KI-Beiträge

## Geltungsbereich

- Vor jeder Änderung den aktuellen Stand dieses Repos und den aktiven Branch prüfen.
- Für den laufenden HoMM-V-Auftrag ausschließlich im Branch `feature/homm5-city-world-combat` arbeiten.
- Keine Änderungen oder Commits auf `main`; das Live-Repo `ymraho/wahagotchi` nicht bearbeiten oder deployen.
- `docs/HOMM5-PRIORITAETEN.md` ist die umsetzungsbezogene Spezifikation. Bei Widersprüchen aktuelle ausdrückliche Nutzerentscheidungen beachten und die Abweichung dokumentieren.

## Vor dem Ändern

1. Zielbild und sichtbare Abnahmekriterien für das Arbeitspaket festlegen.
2. Bestehende Funktionen, Speicherformat, Offline-Cache und abhängige UI-Wege untersuchen.
3. Risiken für Spielstände, Verlust von Daten, Offline-Nutzung und Rückwärtskompatibilität benennen.
4. Änderungen klein und rücknehmbar halten; keine vollständige Neuschreibung des bestehenden Spiels ohne eigene Freigabe.

## Gestaltungs- und Spielregeln

- Grimdark ist der Stil; der frühere Pixel-/Bitstil ist verworfen.
- HoMM V ist eine Referenz für Spielgefühl/Systeme. Keine Originalgrafiken, geschützten Texte oder kopierten Implementierungen verwenden.
- Farben für Clan/Stadt sind eine eigene, persistente Identität. Die vorhandene Kreaturenbemalung nicht dafür umdeuten.
- Einheitentypen erhalten datengetriebene, unterscheidbare Formen. Große Truppzahlen werden als Stapel mit sichtbarer Anzahl dargestellt; keine willkürliche Gesamtobergrenze einführen.
- Feld- und Belagerungskampf verwenden dieselbe taktische Regel-Engine. Manuelle und automatische Schlacht nutzen dieselben Regeln.

## Architektur und Daten

- Den bestehenden Offline-PWA-Kern erhalten. Neue Dateien, Abhängigkeiten und Eingriffspunkte bewusst begrenzen.
- Keine neue Laufzeitabhängigkeit von externen Karten-/Asset-Diensten hinzufügen.
- Bei jeder Spielstandserweiterung Formatversion, Prüfsumme, strikte Validierung, Migration alter Stände sowie Export/Import aktualisieren und testen.
- Neue Welt-, Bewegungs- und Schlachtdaten dürfen nicht ausschließlich in einem separaten, nicht exportierten Browser-Speicher liegen.
- Service-Worker-Cache und Cache-Version für neue Laufzeitdateien aktualisieren; Offline-Start prüfen.

## Dokumentation und Abnahme

- Änderungen laufend im Umsetzungsplan/Changelog festhalten: Zweck, betroffene Dateien, Entscheidungen, Tests und bekannte Einschränkungen.
- Vor Lieferung nicht nur Code lesen: tatsächliche Ansichten rendern und Maus/Touch, Tastatur, Mobilbreite, Reload, Offline und Speicher-Migration prüfen.
- Keine Funktion als fertig melden, solange ihre Abnahmekriterien nicht geprüft sind. Offene Balancingwerte ausdrücklich als vorläufig markieren.
