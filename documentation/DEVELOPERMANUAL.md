# Entwicklerhandbuch
Dieses Entwicklerhandbuch erklärt, wie das BMD-Addon aufgebaut ist und funktioniert.

## `_manifest_.py`
Das Manifest für das BMD-Addon beinhaltet folgende Attribute:
* `name`: Der Name der Anwendung
* `version`: Die aktuelle Version des BMD-Addons
* `author`: Der Autor des BMD-Addons
* `website`: Die Website des Autors
* `license`: Das BMD-Addon ist nach [LGPL-3](../LICENSE) lizenziert
* `category`: Das BMD-Addon ist als Anwendung für die Buchhaltung kategorisiert
* `summary`: Eine Kurzbeschreibung des BMD-Addons
* `application`: Das BMD-Addon ist eine App und wird auch im Appstore angezeigt
* `description`: Eine ausführliche Beschreibung des BMD-Addons
* `depends`: Das BMD-Addon enthält Abhängigkeiten von: `base` und `account`
* `data`: Files die bei der Installation geladen werden: `wizard/bmd_export.xml` und `security/ir.model.access.csv`

## wizard

### `bmd_export.xml`
![image](images/popup_window_.png)
Dieses File beschreibt, wie das Pop-up-Fenster aussieht, in welchem der BMD-Export initiiert wird. Die enthält folgende 
`fields`:
* `period_date_from`: Datepicker zur Auswahl, mit welchem Datum der Beobachtungszeitraum des BMD-Exports beginnt
* `period_date_to`: Datepicker zur Auswahl, mit welchem Datum der Beobachtungszeitraum des BMD-Exports endet
* `company`: Auswahl, für welchen Mandanten der BMD-Export durchgeführt werden soll
* `documents`: Checkbox, ob dem BMD-Export die dazugehörenden Belege angehängt werden soll

### `bmd_export.py`
In diesem Script-File findet die gesamte Logik des BMD-Exports statt.

##### `commercial_round_3_digits(number)`
Führt eine kaufmännische Rundung mitgegebener Beträge zurück.

##### `sanitize_filename(filename)`
Entfernt ungültige Zeichen aus Filename und ersetzt diese durch einen Unterstrich '_'

##### `replace_dot_with_comma(value)`
Ersetzt bei mitgegebenen Werten einen Punkt '.' durch einen Beistrich ','

#### `CsvDownloadController`
Für die Realisierung des Downloads wurde ein HTTP-Controller `CsvDownloadController` realisiert, der einen HTTP-Request
für den Download der Export-Dokumente und Belege zur Verfügung stellt.

##### `download_csv`
Diese Funktion ruft die Methode `combine_to_zip` auf um die Exportdateien in Form eines ZIP-Files zu erstellen und gibt
dieses ZIP-File als Download zurück. Die ZIP-Files werden nach folgenden Format zurückgegeben: 
_"BMD_Export_MandantName_StartDatum_EndDatum.zip"_. Beispiel: _"BMD_Export_YourCompany_240101_240131.zip"_.

#### `AccountBmdExport`
In dieser Klasse wird der BMD-Export und die Erstellung des ZIP-Files realisiert.

##### `checkpoint`
Ihr Hauptzweck ist es, die verstrichene Zeit seit dem letzten gespeicherten Zeitpunkt in der Datenbank zu messen und 
auszugeben, zusammen mit einer benutzerdefinierten Nachricht. Die Methode dient nur zu Testzwecken, um die Performance
des BMD-Addons zu messen.

##### `_check_date_`
Diese Methode überprüft, ob in der Eingabe das Start-Datum später als das End-Datum ist. Wenn dies der Fall ist, wird
eine Fehlermeldung ausgegeben

##### `export_accounts`
Diese Methode iteriert über alle Konten, vergibt eine Kontoart gemäß dem BMD-Standard und gibt die **Sachkonten** als
CSV-File zurück.

##### `export_costumers`
Diese Methode iteriert über alle Partner (Kunden & Lieferanten) und gibt die **Personenkonten** als CSV-File zurück.

##### `get_account_movements`
Diese Methode iteriert über alle Journal-Elemente, unterscheidet zwischen Ausgangsrechnungen, Eingangsrechnungen,
Fremdwährungsbuchungen, Bankkonto- & Kassenbuchungen und Sonderbuchungen. 
Hier geschieht auch das Mapping der Buchungssymbole:

| Odoo-Buchungssymbol | BMD-Buchungssymbol |
|---------------------|--------------------|
| `sale`              | `AR`               |
| `purchase`          | `ER`               |
| `general`           | `SO`               |
| `cash`              | `KA`               |
| `bank`              | `BK`               |

Und noch ein gesondertes Mapping für Eingangs- und Ausgangsrechnungen:

| Odoo-Buchungssymbol | BMD-Buchungssymbol |
|---------------------|--------------------|
| `out_invoice`       | `AR`               |
| `in_invoice`        | `ER`               |
| `out_refund`        | `GU`               |
| `in_refund`         | `EG`               |


Alle Beträge werden noch einmal kaufmännisch
gerundet und Beleg-Informationen werden angehängt. Am Ende werden die **Bewegungszeilen** als Array zurückgegeben.

##### `export_attachments`
Diese Methode gibt alle Belege zurück, die den Konto-Bewegungen angehängt sind.

##### `export_account_movements`
Die Methode bekommt alle **Bewegungszeilen** aus der `get_account_movements`-Funktion, verpackt diese in ein CSV-File und gibt
dieses CSV-File zurück.

##### `execute`
Diese Methode stößt den gesamten Export-Prozess an und wird von dem Button aus dem Pop-up-Fenster ausgeführt. Hier wird 
der HTTP-Request angestoßen: `action = {'type': 'ir.actions.act_url', 'url': '/download', 'target': 'self', }`.

##### `combine_to_zip`
In dieser Methode werden die CSV-Files aus `export_accounts`, `export_costumers` & `export_account_movements` und die
Belege aus `export_attachments` in einem ZIP-File gepackt und zurückgegeben.

## static / description
In diesem Verzeichnis befindet sich für das BMD-Addon ein Logo-Bild, `icon.PNG`.

## security

### `ir.model.access.csv`

Dieses File wird benötigt, um das BMD-Addon dem Basis-User zur Verfügung zu stellen. Ansonsten wäre die Anwendung nur 
für den Superuser erreichbar.

| id                       | name              | model_id:id       | group_id:id     | perm_read | perm_write | perm_create | perm_unlink |
|--------------------------|-------------------|-------------------|-----------------|-----------|------------|-------------|-------------|
| access_model_account_bmd | model_account_bmd | model_account_bmd | base.group_user | 1         | 1          | 1           | 1           |
