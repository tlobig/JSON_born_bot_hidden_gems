
# JSON Born bot

Ein kleines Hilfstool für [Hidden Gems](https://hiddengems.gymnasiumsteglitz.de/)

Mit diesem Bot kann man das Verhalten eines Bots aus einer Aufzeichnung für den Runners verfügbar machen.

Sinnvoll um den eigenen Bot zu debuggen bei 1vs1 - natürlich bekommt man nur exakt die Ausgaben aus den

Beispielaufruf:

```batch
ruby runner.rb  --seed 1234 --width 49 --height 24 --max_tps=0   ../json_born -- ../json_born/test.json.gz 0
```

Die Datei test.json.gz ist die demo-stage2@0.1-1234.json.gz, die Aufzeichnung auf der Stage-Seite für die Stage 2 Part 0.1

optionale Parameter:
erster Parameter: Der Pfad zu einer Aufzeichnung, test.json.gz wenn man keinen Parameter angibt
zweiter Parameter: Bot Index, 0 ist der erste Bot, 1 ist der zweite Bot - macht nur bei 1vs1-Replays Sinn

