# Hargassner Nano für Home Assistant

Lokale, rein lesende Integration für Hargassner-Pelletheizungen mit Touch-Steuerung
(Nano.2, Nano.4, Nano-PK, Classic, HSV, Eco-HK und Verwandte). Sie liest den Datenstrom, den die
Heizung an ihrem Netzwerkanschluss ausgibt. Cloud, Benutzerkonto und zusätzliche
Hardware sind nicht nötig.

[English version](README.md)

![Die Anlagenkarte: Pellets wandern zum Kessel, das Feuer brennt, Wasser fließt zum Puffer und zu den Heizkreisen](docs/images/system-de.webp)

Die Integration bringt ein eigenes animiertes Dashboard mit, siehe
[Dashboard](#dashboard). Alle Bilder zeigen erfundene Werte.

- Einrichtung in der Oberfläche. Die Integration erkennt das Datenformat deiner
  Firmware und zeigt dir einige entschlüsselte Werte zum Vergleich mit dem Display der
  Heizung, bevor etwas angelegt wird.
- 17 Firmware-Formate sind eingebaut. Für jede andere Firmware fügst du die
  Beschreibung ein, die die Heizung selbst schreibt (siehe
  [Meine Firmware ist nicht dabei](#meine-firmware-ist-nicht-dabei)). Sendet die Heizung
  ein paar Werte mehr, als sie beschreibt, werden deren Stellen erkannt.
- Sendet die Heizung ein unerwartetes Format (zum Beispiel nach einem Firmware-Update),
  werden die Entitäten „nicht verfügbar“ und es erscheint ein Reparaturhinweis. Falsche
  Werte werden nie angezeigt. Der Hinweis erkennt das neue Format und zeigt dir vor dem
  Umstellen ein paar Werte.
- Entitätsnamen und Betriebszustände gibt es auf Deutsch und Englisch.
- Die Integration hört nur zu. Sie sendet nichts an die Heizung und kann keine
  Einstellung verändern.

> Dies ist ein Community-Projekt, das nicht mit Hargassner verbunden ist und von
> Hargassner nicht unterstützt wird.

## Entitäten

Angelegt wird, was die Heizung liefert. Entitäten nicht vorhandener Anlagenteile
(zweiter Heizkreis, Puffer, Boiler) werden deaktiviert angelegt. Das Dashboard zeigt nur
Anlagenteile mit aktivierten Entitäten: Um einen Teil auszublenden oder hinzuzufügen,
deaktivierst oder aktivierst du seine Entitäten.

| Entität | Hinweis |
|---|---|
| Betriebszustand | Aus, Zündung, Leistungsbrand, Entaschung, ... |
| Störung, Fehlerstatus | Text der aktuellen Störung und ein Problem-Sensor |
| Kessel-, Rücklauf-, Abgas- und Brennraumtemperatur | |
| Kessel Solltemperatur, Leistung, Restsauerstoff, Saugzug | |
| Außentemperatur (aktuell und Mittel) | |
| Puffer Temperatur oben / Mitte / unten, Füllgrad, Solltemperatur | |
| Warmwasserboiler A, 1 bis 3 und B: Temperatur, Ladepumpe | |
| Heizkreise A, 1 bis 6 und B: Vorlauftemperatur, Vorlauf-Soll, Pumpe, Raumtemperatur, Raum-Soll | Raumwerte brauchen ein Raumgerät |
| Silostand, Pelletverbrauch | Verbrauch ist ein Zähler in kg |
| Pelletenergie | kWh, für das Energie-Dashboard |
| Rücklauf-/Pufferpumpe | |

Mit der Option *Entitäten für alle übrigen Kanäle anlegen* kommt jeder weitere Wert und
jedes Statusbit der Heizung (oft mehr als 150) als deaktivierte Diagnose-Entität dazu,
benannt wie in der Heizung, zum Beispiel `Tplat` oder `ES Run`.

## Voraussetzungen

- Home Assistant 2025.10 oder neuer. Entwickelt und getestet mit 2026.11.
- Die Touch-Steuerung der Heizung hängt per Kabel im Netzwerk und ist von Home
  Assistant aus erreichbar. Die IP-Adresse steht am Display in den
  Netzwerkeinstellungen. Gib der Heizung im Router eine feste Adresse.
- Port 23 der Heizung ist erreichbar. Das Hargassner-Internet-Gateway und die App
  werden nicht gebraucht.

## Sicherheit

- Port 23 der Heizung hat weder Passwort noch Verschlüsselung. Wer ihn erreicht, kann
  die Werte der Heizung mitlesen. **Gib Port 23 niemals ins Internet frei** (keine
  Portweiterleitung). Lass die Heizung im lokalen Netz, am besten in einem eigenen
  Netz (VLAN) für solche Geräte. Ist die eingerichtete Adresse eine öffentliche
  Internetadresse, warnt dich ein Reparaturhinweis.
- Die Integration braucht weder Internetzugang noch ein Konto. Sie liest nur von der
  Heizung und sendet nie etwas an sie.
- Diagnosedateien enthalten die letzte Datenzeile und die entschlüsselten Werte, aber
  nicht die Adresse der Heizung.

## Installation

### Marketplace (Home Assistant 2026.11 und neuer) oder HACS

1. **Einstellungen → Marketplace** öffnen, bei Home Assistant 2026.10 und älter **HACS**.
2. Nach **Hargassner Nano** suchen und die Integration installieren.
3. Home Assistant neu starten.

### Von Hand

Den Ordner `custom_components/hargassner_nano` in den Ordner `custom_components`
deiner Home-Assistant-Konfiguration kopieren und Home Assistant neu starten.

## Einrichtung

1. *Einstellungen → Geräte & Dienste → Integration hinzufügen → Hargassner Nano*.
2. Einen Namen und die IP-Adresse der Heizung eingeben.
3. Die Integration liest eine Zeile von der Heizung und wählt das passende Format. Du
   siehst einige aktuelle Werte, zum Beispiel Kesseltemperatur, Außentemperatur und
   Pelletlagerstand. Vergleiche sie mit dem Display der Heizung und schließe ab.

Haben mehrere eingebaute Formate die Länge der Datenzeile deiner Heizung, wirst du
gefragt. Wähle das Format deiner Firmware-Version und prüfe die Werte.

Um später die Adresse zu ändern, im Menü des Eintrags *Neu konfigurieren* wählen. Nach
einem Firmware-Update erkennt der Reparaturhinweis das Format neu (siehe
[Fehlersuche](#fehlersuche)).

## Dashboard

Die Integration enthält ihre Dashboard-Karten und lädt sie selbst. Du musst nichts
zusätzlich installieren und keine Ressource eintragen.

![Das Dashboard mit Heizungsanlage, Kessel, Puffer und Warmwasser, Heizkreisen und Pellets](docs/images/dashboard-de.webp)

*Einstellungen → Dashboards → Dashboard hinzufügen → Hargassner Heizung* legt das ganze
Dashboard an. Steht es in deiner Version von Home Assistant dort nicht, lege ein leeres
Dashboard an, öffne es, wähle *Bearbeiten → drei Punkte → Raw-Konfigurationseditor* und
ersetze den Inhalt durch:

```yaml
strategy:
  type: custom:hargassner-dashboard
  # silo_capacity: 6000  # optional, in kg, siehe unten
```

Das Dashboard entsteht bei jedem Öffnen aus den Entitäten deiner Heizung. Teile ohne
Entitäten fehlen, und Entitäten, die du später aktivierst, erscheinen von selbst.
Ausgeblendete Entitäten bleiben ausgeblendet. Eine zweite Seite listet alle Entitäten.

Die Karten stehen auch in der Kartenauswahl jedes anderen Dashboards:

| Karte | Zeigt |
|---|---|
| `custom:hargassner-system-card` | Die ganze Anlage: Pellets, Kessel, Puffer, bis zu drei Warmwasserboiler und vier Heizkreise |
| `custom:hargassner-boiler-card` | Feuer, Leistung, Betriebsphase, Kesseltemperatur mit Sollwert, Abgas und mehr |
| `custom:hargassner-storage-card` | Temperaturschichten im Puffer, alle Warmwasserboiler und ihre Pumpen |
| `custom:hargassner-circuits-card` | Vorlauf-, Soll- und Raumtemperatur und die Pumpe jedes Heizkreises |
| `custom:hargassner-pellets-card` | Vorrat, Verbrauch der letzten sieben Tage und wie lange der Vorrat reicht |

Alle Optionen lassen sich im visuellen Editor einstellen:

| Option | Bedeutung |
|---|---|
| `device_id` | Die angezeigte Heizung. Ohne Angabe ist es die erste. |
| `silo_capacity` | Fassungsvermögen des Silos in kg, für die Füllhöhe in der Zeichnung (Anlagen- und Pelletkarte, Dashboard). Ohne Angabe gilt der höchste Stand der letzten 12 Monate als voll. |

![Die Heizungsanlage ausgeschaltet, beim Zünden, mit einer Störung und ohne Verbindung](docs/images/states-de.webp)

- Die Animationen folgen den Werten: Das Feuer richtet sich nach Betriebszustand und
  Leistung, Wasser bewegt sich nur dort, wo eine Pumpe läuft, und die Farben zeigen die
  Temperaturen. Die Förderschnecke meldet die Heizung nicht, deshalb wandern die Pellets,
  solange sie zündet oder brennt.
- Ein fehlender Wert wird als unbekannt angezeigt, nie als „aus“ oder „keine Störung“.
- *Reicht noch etwa* teilt den Vorrat durch den Durchschnittsverbrauch der letzten vollen
  Tage. Beides kommt aus der Statistik von Home Assistant, die mit der Einrichtung beginnt.
- Die Karten gibt es auf Deutsch und Englisch. Sie folgen dem hellen oder dunklen Design
  und stehen still, wenn dein Gerät Bewegungen reduzieren soll. Ein Tipp auf einen Wert
  öffnet seine Details.
- Die Karten zeigen nur an. Wie die Integration können sie an der Heizung nichts
  verändern.

## Unterstützte Heizungen und Firmware

Die Firmware bestimmt, wie viele Werte die Heizung sendet und was sie bedeuten. Die
Firmware-Version steht am Touch-Display.

| Format | Werte pro Zeile | Stand |
|---|---|---|
| Nano.2 | 124 | Mit dem Display der Nano.2 des Autors abgeglichen |
| Nano.4, V14.1HAR.q | 177 | Beschreibung und Datenzeile einer Nano.4 25, siehe [Issue #4](https://github.com/VierNeunStein/hargassner_nano/issues/4) |
| Eco-HK, V30.0HAR.e1 | 144 | Beschreibung und Datenzeilen einer Eco-HK 50.4, siehe [Issue #7](https://github.com/VierNeunStein/hargassner_nano/issues/7) |
| Nano.2, V14.1HAR.q1 | 120 | Aus einer Aufzeichnung des Herstellers |
| Nano-PK Plus, V14.1HAR.q | 121 | Community |
| Nano.2 / Nano-PK, V14.1HAR.q1, Variante mit 9 Statusworten | 121 | Community |
| Nano.2, V14.1HAR.q mit Solar und 3 Heizkreisen | 140 | Community |
| Nano.2, V14.1HAR.q mit Zusatzpuffer und AUP | 155 | Community |
| Nano-PK / HSV, V14.0HAR.q | 120 | Community |
| Nano-PK, V14.0o3 | 113 | Community |
| Nano-PK, V14.0n2 | 135 | Community |
| Nano-PK, V14.0n | 112 | Community |
| Nano-PK / Classic Lambda, V14.0m | 154 | Community |
| Nano-PK, V14.0l | 149 | Community |
| Nano-PK, V14.0k | 190 | Community |
| HSV / Classic, V14.0d | 171 | Community |
| Nano, V40.0HAR.az15 | 157 | Community |

Die *Community*-Formate haben die unter [Dank](#dank) genannten Projekte gesammelt. Der
Autor kann nur das erste selbst testen. Nutze deshalb die Werteprüfung bei der
Einrichtung und melde Formate, die funktionieren oder nicht funktionieren.

## Meine Firmware ist nicht dabei

Jede Heizung kann ihr Datenformat selbst beschreiben:

1. Am Touch-Display die Aufzeichnung auf SD-Karte aktivieren und für einige Minuten
   eine SD-Karte einstecken.
2. Auf der Karte liegt eine Datei wie `DAQ00000.DAQ`. Öffne sie in einem Texteditor.
3. Weit oben steht ein Block, der mit `<DAQPRJ>` beginnt und mit `</DAQPRJ>` endet.
   Kopiere den ganzen Block.
4. Bei der Einrichtung *Beschreibung der Heizung verwenden (DAQPRJ)* wählen und den
   Block einfügen. Hat kein eingebautes Format die Länge der Datenzeile deiner
   Heizung, erscheint dieser Schritt von selbst.

Bitte eröffne zusätzlich ein Issue und hänge den Block an, damit das Format für alle
mit derselben Firmware eingebaut werden kann.

### Der Block beschreibt weniger Werte, als die Heizung sendet

Manche Heizungen senden ein paar Werte, die in ihrer eigenen Beschreibung fehlen. Die
Integration erkennt deren Stellen an den Zahlenformaten der Datenzeile und lässt sie aus.
Die Werteprüfung nennt dann ihre Anzahl. Auch Umlaute und Gradzeichen, die beim Öffnen der
Datei mit dem falschen Zeichensatz beschädigt wurden, werden repariert.

Das geschieht nur, wenn das Ergebnis sicher ist. Könnte eine Entität den falschen Wert
bekommen, erscheint stattdessen die Meldung, dass der Block eine andere Anzahl von Werten
beschreibt. Stammt der Block von dieser Heizung, kannst du ihn dann von Hand ergänzen:

1. Besorge dir eine Datenzeile der Heizung, zum Beispiel mit `tools/capture.py` (siehe
   [Fehlersuche](#fehlersuche)), und vergleiche sie mit den Kanälen des Blocks. Der erste
   Wert nach `pm` gehört zu Kanal 0. Suche die Stelle, ab der die Werte nicht mehr passen,
   zum Beispiel eine Temperatur von `120.0` bei einem Pumpenstatus.
2. Füge dort einen Kanal ein: `<CHANNEL id='61' name='unused 1'/>`. Kanäle, deren Name mit
   `unused` beginnt, werden nie zu Entitäten.
3. Erhöhe die `id` aller analogen Kanäle dahinter um eins, sodass keine Nummer fehlt oder
   doppelt vorkommt. Wiederhole das, bis die Anzahl der Werte stimmt.
4. Füge den Block ein und vergleiche die Werte mit dem Display der Heizung.

Um eine Beschreibung später zu korrigieren, wähle *Neu konfigurieren* und *Beschreibung der
Heizung verwenden (DAQPRJ)*. Die verwendete Beschreibung ist dort schon eingetragen.

## Optionen

*Einstellungen → Geräte & Dienste → Hargassner Nano → Konfigurieren*

| Option | Standard | Bedeutung |
|---|---|---|
| Abfrageintervall | 60 s | Wie oft die Werte gelesen werden (10 bis 3600 s) |
| Heizwert der Pellets | 4,8 kWh/kg | Grundlage für den Sensor Pelletenergie |
| Entitäten für alle übrigen Kanäle anlegen | aus | Siehe [Entitäten](#entitäten) |

## Energie-Dashboard

Der Sensor *Pelletenergie* summiert die verbrannten Pellets mal Heizwert. Trage ihn
unter *Einstellungen → Dashboards → Energie → Gasverbrauch* ein, dann siehst du die
Heizenergie neben dem Strom. Es ist der Energieinhalt des Brennstoffs, nicht die
abgegebene Wärme. Wer lieber die Wärme sehen will, multipliziert den Heizwert mit dem
Wirkungsgrad des Kessels.

Die Heizung zählt ganze Kilogramm, der Sensor steigt also in Schritten von etwa 5 kWh.
Ein geänderter Heizwert wirkt nur auf Pellets, die danach verbrannt werden.

## Fehlersuche

- **Keine Verbindung:** Adresse prüfen, ob das Netzwerkkabel an der Touch-Steuerung
  steckt und ob Port 23 zwischen Home Assistant und Heizung nicht gesperrt ist.
- **Werte sind falsch:** Das gewählte Format gehört nicht zu deiner Firmware. *Neu
  konfigurieren* wählen und ein anderes Format nehmen oder die Beschreibung der Heizung
  verwenden.
- **Entitäten nach einem Firmware-Update nicht verfügbar, mit Reparaturhinweis:** den
  Hinweis unter *Einstellungen → System → Reparaturen* öffnen und bestätigen. Das
  Format wird neu erkannt, vorher siehst du ein paar Werte. Passt kein eingebautes
  Format, sagt der Hinweis das: Dann *Neu konfigurieren* wählen und ein Format auswählen
  oder die Beschreibung der Heizung verwenden.
- **Reparaturhinweis „wird über das Internet erreicht“:** Die Adresse der Heizung ist
  öffentlich, Port 23 ist also aus dem Internet erreichbar. Die Portweiterleitung im
  Router entfernen, die lokale Adresse oder ein VPN verwenden, dann *Neu konfigurieren*
  wählen.
- **Ein Problem melden:** Auf der Geräteseite *Diagnose herunterladen* wählen und die
  Datei an das Issue hängen. Sie enthält die letzte Datenzeile und die entschlüsselten
  Werte, aber nicht die Adresse deiner Heizung.
- **Debug-Protokoll:**

  ```yaml
  logger:
    logs:
      custom_components.hargassner_nano: debug
  ```

- **Ohne Home Assistant:** `python tools/capture.py 192.168.1.50 --all` (Python 3.12
  oder neuer, keine Pakete nötig) zeigt, was die Heizung sendet und wie jedes
  eingebaute Format es entschlüsselt. Mit `--daqprj DAQ00000.DAQ` verwendet das Skript die
  Beschreibung aus dieser Datei.

## So funktioniert es

Die Touch-Steuerung sendet jede Sekunde eine Textzeile an jeden Client, der mit ihrem
Port 23 verbunden ist: das Wort `pm`, dann alle Analogwerte, dann mehrere Statusworte,
deren Bits Pumpen, Motoren und Schalter sind. Die Integration verbindet sich einmal pro
Abfrageintervall, liest eine vollständige Zeile und trennt wieder. So bleibt der Port
die meiste Zeit für andere Werkzeuge frei. Welche Position was bedeutet, steht im
Format, geschrieben im selben `DAQPRJ`-Aufbau, den die Heizung in ihren eigenen
Aufzeichnungen verwendet.

Die Heizung schreibt manche Werte immer ohne und manche immer mit zwei
Nachkommastellen. Daran unterscheidet die Integration Formate gleicher Länge und
erkennt Zeilen, die nicht zum eingestellten Format gehören.

## Umstieg von Version 1.x

Neue Version installieren und neu starten. Der vorhandene Eintrag läuft weiter: Das
Format wird beim ersten Start erkannt, alle Entitäten behalten ihre IDs und ihren
Verlauf. Was sich ändert:

- Der Zustand von *Betriebszustand* ist jetzt ein fester englischer Schlüssel wie
  `full_firing`, der übersetzt angezeigt wird (vorher deutscher Text). Automationen,
  die den Zustand vergleichen, müssen angepasst werden.
- Die Attribute `stoerungsnummer` und `beschreibung` heißen jetzt `code` und
  `description`.
- Es kommen neue Entitäten dazu, die meisten deaktiviert: weitere Heizkreise,
  Raumtemperaturen, Boilerladepumpe, Pelletenergie.

## Dank

- [nano_pk](https://github.com/TheRealKillaruna/nano_pk) von TheRealKillaruna und
  [IP-HargassnerIntegration](https://github.com/bauer-group/IP-HargassnerIntegration)
  der BAUER GROUP haben die Kanallisten vieler Firmware-Versionen gesammelt. Die
  eingebauten Formate und Störungstexte dieser Integration beruhen auf ihrer Arbeit.
  Beide sind einen Blick wert, etwa wenn du lieber eine dauerhafte Verbindung mit
  Aktualisierung im Sekundentakt möchtest.
- [Jahislove](https://github.com/Jahislove) hat die erste Analyse des Datenstroms
  veröffentlicht, auf der diese Projekte aufbauen.

## Lizenz

[MIT](LICENSE). Die eingebauten Formate und Störungstexte beruhen auf Daten aus
nano_pk (Apache-2.0) und IP-HargassnerIntegration (MIT); deren Lizenzhinweise stehen in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
