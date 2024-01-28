# Benutzerhandbuch
Das Benutzerhandbuch erklärt, wie das BMD-Addon für Odoo zu installieren ist und wie es verwendet ist.

## Installation
Um das BMD-Addon installieren zu können, muss das `bmd_interface`-Verzeichnis in den Addon-Ordner der Odoo-Instanz
platziert werden. Nachdem in Odoo die App-Liste aktualisiert ist, steht das BMD-Addon zum Download zur Verfügung 

![image](images/app_list.png)

## Anwendung
Nach der erfolgreichen Installation steht der BMD-Export in der Kategorie **Rechnungsstellung**, im Reiter **Buchhaltung**,
unter **Aktionen** zur Verfügung

![image](images/export_btn.png)

Bei Betätigung des Buttons `BMD-Export` öffnet sich ein Pop-up-Fenster mit einem Formular. In diesem Formular müssen 
folgende Informationen mitgegeben werden:

* **Von:** Datum, mit welchem der Beobachtungszeitraum für den Export startet
* **Bis:** Datum, mit welchem der Beobachtungszeitraum für den Export endet
* **Mandant:** Firma, für welche die Finanzbuchhaltung exportiert werden soll
* **Dokumente ausgeben?** Ob die Belege zu den dazugehörigen Kontobewegungen angehängt werden soll

![image](images/popup_window_filled.png)

Nach Betätigung des `EXPORT`-Buttons, wird der Export-Prozess gestartet und über den Webbrowser gedownloadet.

Das ZIP-File, welches sich nun im Downloads-Ordner ihres Systems befinden sollte, liegen nun folgende Dateien:

* ein CSV-File für die **Sachkonten**
* ein CSV-File für die **Personenkonten**
* ein CSV-File für die **Buchungszeilen**
* alle **Belege**, die ihren Buchungszeilen angehängt sind

Diese Dateien können nun von Ihrem Steuerberater in das BMD importiert werden.

## Hinweise zur Buchhaltung in Odoo

### Anlegen der Personenkonten
Für das BMD ist es besonders wichtig, dass Sachkonten-Nummern und Personenkonten-Nummern sich im Zahlenbereich nicht
überschneiden. Daraus empfehlen wir Folgendes:

* Legen Sie **Sachkonten** immer mit **4-stelligen** Kontonummern an
* und legen Sie **Personenkonten** immer mit **6-stelligen** Kontonummern an

Wenn sich die Kontonummern der Sachkonten und die der Personenkonten überschneiden, werden die Export-Dateien nicht 
erfolgreich in das BMD eingespielt werden können.

### Anlegen von Steuersätzen
Um für BMD kompatible Steuercodes zu produzieren, müssen die Steuern in Odoo nach einem bestimmten Schema benannt werden.
Für eine erfolgreiche Zuordnung der Odoo-Steuersätze zu den BMD-Steuercodes müssen benötigt die Bezeichnung ein Suffix:
"BMDSC + BMD-Steuercode"

**Beispiel:** _UST_022 Normalsteuersatz 20 % - BMDSC001_

Dafür gibt es [hier](TAXCODES.md) eine Tabelle, um die Steuersätze in Odoo richtig eingepflegt werden können.
