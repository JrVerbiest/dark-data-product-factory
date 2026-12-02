# Stakeholder interviews

Last week you interviewed four people who know how Leuven's data is counted. [The videos are here](https://drive.google.com/drive/folders/1leBGKSYqUAYjqGTjc4boun9yTOA5HH-t): one
story per video, six in all (Bram tells three), about twelve minutes together. The slides build up with the story, and the detail is in what people say.
None of it is written down anywhere in the data: the data shows *what* happened, not how the city counts it.

Your agents don't watch videos. If you want your factory to know what was said, you have to put it
there yourself (instructions, a skill, a semantic model, a tool). Everything holds for every request,
not only for one.

The requests and the data are in Dutch, the interviews in English: a *gewone werkdag* is a working
day, *vol* is full, a *buurt* is a neighbourhood, a *melding* is a report, a *kamer* is a student room.

## Who is who

Residents send their questions to the city; the data team answers them. When two
people define a term differently, the owner of the term decides.

```mermaid
flowchart TD
    city["<b>City of Leuven</b>"]
    city --> data["<b>Data team</b><br/>Bram Wouters, data officer<br/><i>you: the answers</i>"]
    city --> mob["<b>Mobility</b><br/>Ilse Maes, parking"]
    city --> hous["<b>Housing</b><br/>Sara Janssens, student rooms"]
    city --> vol["<b>Telraam</b><br/>Koen De Smet, volunteer"]

    data -.-|owns| t2(["what a question means, residents, buurten, reports"])
    mob -.-|owns| t3(["parkings, occupancy"])
    hous -.-|owns| t4(["koten, students"])
    vol -.-|owns| t5(["traffic counts"])
```

## The stories

| Who | Stories (one video each) |
|---|---|
| Bram Wouters, city data officer | Kessel-Lo called · The neighbourhood that grew 300 percent · The sweeper who reported himself |
| Ilse Maes, mobility (parking) | The sign said full |
| Sara Janssens, housing (student rooms) | The street with too few people |
| Koen De Smet, Telraam volunteer | Marie's spreadsheet |

The people are invented. Telraam is real, and so are the Statbel, Telraam and weather
figures; [data/README.md](../data/README.md) says which tables are synthetic.
