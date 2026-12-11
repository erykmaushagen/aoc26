INF = float("inf")


def read_input(path : str) -> list[str]:
    instructions : list[str] = []
    with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                instructions.append(line)
    return instructions


def zusammenfassen(bereiche: list) -> list:
    aenderungen = {}
    for von, bis, anzahl in bereiche:
        aenderungen[von] = aenderungen.get(von, 0) + anzahl
        aenderungen[bis + 1] = aenderungen.get(bis + 1, 0) - anzahl

    punkte = sorted(aenderungen)
    ergebnis = []
    aktuell = 0
    for i in range(len(punkte) - 1):
        aktuell += aenderungen[punkte[i]]
        von = punkte[i]
        bis = punkte[i + 1] - 1
        if aktuell == 0:
            continue
        # gleicher Nachbar direkt davor -> einfach verlängern
        if ergebnis and ergebnis[-1][2] == aktuell and ergebnis[-1][1] + 1 == von:
            ergebnis[-1] = (ergebnis[-1][0], bis, aktuell)
        else:
            ergebnis.append((von, bis, aktuell))
    return ergebnis


def calculate_part2(instructions: list[str]) -> int:
    bereiche = [(-INF, INF, 1)]

    for line in instructions:
        rechnung, _, bedingung = line.partition(" if ")
        teile = rechnung.split()

        neue_bereiche = []
        for von, bis, anzahl in bereiche:
            if bedingung:
                _, op, limit = bedingung.split()
                limit = int(limit)
                if op == "<":
                    ja = (von, min(bis, limit - 1))
                    nein = (max(von, limit), bis)
                else:
                    ja = (max(von, limit + 1), bis)
                    nein = (von, min(bis, limit))
            else:
                ja = (von, bis)
                nein = (1, 0)  

            if nein[0] <= nein[1]:
                neue_bereiche.append((nein[0], nein[1], anzahl))

            if ja[0] <= ja[1]:
                if teile[2] == "acc":       # acc = acc + X
                    x = int(teile[4])
                    neue_bereiche.append((ja[0] + x, ja[1] + x, anzahl))
                else:                       # acc = X - acc
                    x = int(teile[2])
                    neue_bereiche.append((x - ja[1], x - ja[0], anzahl))

        bereiche = zusammenfassen(neue_bereiche)

    for von, bis, anzahl in bereiche:
        if von <= 2026 <= bis:
            return anzahl
    return 0


if __name__ == "__main__":
    print("result second: ", calculate_part2(read_input("input.txt")))