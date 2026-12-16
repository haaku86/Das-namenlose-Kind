# So arbeiten wir zusammen

Die Geschichte steckt in **einer** Datei:

> **`prototyp/Das namenlose Kind.html`**

Das ist die maßgebliche Fassung. Du bearbeitest sie in Twine, Claude bearbeitet sie über GitHub. Die Datei wandert zwischen uns hin und her wie ein **Staffelstab**: Es arbeitet immer nur einer daran.

---

## Einmalig einrichten

1. **GitHub Desktop:** *File → Clone Repository* und `Das-namenlose-Kind` wählen. Merk dir den Ordner, z. B. `Dokumente/GitHub/Das-namenlose-Kind`.
2. Wähl oben in GitHub Desktop den Branch **`claude/clever-planck-3g45k4`**, bis wir ihn in `main` übernehmen.
3. **Twine:** *Bibliothek → Importieren* und `prototyp/Das namenlose Kind.html` aus diesem Ordner wählen.

---

## Du bist dran (du schreibst in Twine)

1. **Pull:** In GitHub Desktop auf *Fetch origin* und dann *Pull* klicken. So hast du sicher Claudes letzten Stand.
2. **Importieren:** Falls Claude zuletzt etwas geändert hat, in Twine *Bibliothek → Importieren* und die Datei wählen. Die Frage nach dem Ersetzen mit **Ersetzen** beantworten.
3. **Schreiben** in Twine.
4. **Veröffentlichen:** In Twine *Build → Als Datei veröffentlichen* („Publish to File“) wählen. Speichern in den Ordner `prototyp/` und die alte Datei **überschreiben**. Der Name `Das namenlose Kind.html` wird schon vorgeschlagen.
5. **Hochladen:** In GitHub Desktop unten links eine kurze Notiz eintragen, z. B. „Dorf und Taverne geschrieben“, dann *Commit* und *Push origin*.
6. Claude Bescheid geben: **„Du bist dran.“**

## Claude ist dran

1. Claude holt sich die Datei, arbeitet daran und lädt sie wieder hoch.
2. Claude sagt dir, was sich geändert hat.
3. Du machst weiter bei **„Du bist dran“, Schritt 1**.

---

## Wichtig

- **Nie gleichzeitig.** Solange Claude dran ist, nichts in Twine ändern, sonst überschreibt einer den anderen.
- **Immer erst Pull, dann Import.** Sonst arbeitest du auf einem alten Stand.
- **Nichts geht verloren.** GitHub merkt sich jede Version. In GitHub Desktop siehst du unter *History* alle Stände, und Claude kann jeden davon zurückholen.
- **Hast du dich vertan** (vergessen zu pullen, gleichzeitig gearbeitet …)? Einfach Claude sagen, das lässt sich entwirren.

## Wo was in Twine steckt

| Was | Wo in Twine |
|---|---|
| Geschichte | die Passagen auf der Story-Karte |
| Regeln, Kampf, Grafik, Ton | *Story → Details → JavaScript* |
| Aussehen | *Story → Details → Stylesheet* |
| Makros für neue Passagen | siehe [prototyp/README.md](prototyp/README.md) |

Am JavaScript und am Stylesheet arbeitet am besten nur Claude. Die Passagen gehören dir.
