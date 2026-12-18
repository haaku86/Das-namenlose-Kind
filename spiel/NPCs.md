# NPCs

Hier trägst du Figuren ein, die im Spiel vorkommen sollen. Claude holt sich daraus Namen, Figuren und Quests und mischt sie mit eigenen Ideen in die Kapitel.

Pro Figur ein Abschnitt. Es reicht auch ein Stichwort, Claude fragt nach, wenn etwas unklar ist. Wenn eine Figur in ein bestimmtes Kapitel oder an einen bestimmten Ort soll, schreib es dazu.

Ist eine Figur eingebaut, ergänzt Claude darunter eine Zeile **Im Spiel:** mit Kapitel und Passage.

## Vorlage

```
### Name
**Beschreibung:** Wer ist das, wie sieht sie/er aus, wie redet sie/er?
**Quest:** Was will die Figur vom Spieler, was gibt es dafür?
**Wo/wann (optional):** Ort oder Kapitel, falls gewünscht
```

---

## Deine Figuren

### Spinni Immerfroh
**Beschreibung:** Eine junge Frau mitte 20, freundliches, fröhliches Gesicht. Verkauft Obst aus dem "Alten Land". 
**Quest:** Wird in jedem Kreis bis zu 2 mal auftauchen. Stellen egal. Schenkt bei jedem Treffen dem Spieler einen Apfel. Dies ist aber keine Ration, sondern ein gegenstand der bei nutzung außerhalb des Kampfes ein Event aulöst. Am Ende des 3. Kreises trifft der Spieler dann zum letzten Mal auf sie. Was der Apfel bewirkt, was für ein Event auslöst und was am Ende des 3. Kreises dann passiert überlasse ich Claude Code.
**Wo/wann:** Überlasse ich Claude Code, um sie an den passenden Stellen auftreten zu lassen.
**Nachtrag (aus dem Gespräch mit Claude):** Nebenquest, die nebenher mitläuft und nichts mit der Hauptgeschichte zu tun hat. Am Ende soll aber ein eigener Twist stehen, mit dem der Spieler nicht rechnet. Ob Spinni gut oder böse ist und ob die Äpfel überhaupt etwas bewirken, entscheidet Claude.
**Im Spiel:** Apfel (`spinniapfel`) und Porträt (`spinni`) stehen im Code. Begegnungen ab Kapitel 6, ganzer Plan in `STORY.md`, Abschnitt 16. Kapitel 6: „Ein Karren ohne Pferd“ (1. Kreis und freies Spiel, am Anleger) und „Eine Frau an der Reling“ (2. Kreis, nachts an Deck). Kapitel 7: „Der Apfelbaum im Lager“ (2. Kreis, im Lager der Dornauer vor Graufels). Kapitel 8: „Ein Apfelbaum im Schnee“ (3. Kreis, zwischen den Gräbern vor der Bibliothek der Asche). Kapitel 9: „Äpfel unter der Brücke“ (1. Kreis und freies Spiel, unter der großen Brücke der Unterstadt von Vantheim). Kapitel 10: „Der Garten, in dem es blüht“ (3. Kreis, Finale der Nebenquest im Palastgarten der stehenden Stadt, mit dem geheimen Ende „Der Apfelbaum“). In Kapitel 11 und 12 tritt sie nicht auf.