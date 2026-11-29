"""Finais da Libertadores 1960-2026: (ano, país campeão, clube campeão, país vice, clube vice)."""
FINAIS = [
 (1960,"URU","Peñarol","PAR","Olimpia"),(1961,"URU","Peñarol","BRA","Palmeiras"),
 (1962,"BRA","Santos","URU","Peñarol"),(1963,"BRA","Santos","ARG","Boca"),
 (1964,"ARG","Independiente","URU","Nacional"),(1965,"ARG","Independiente","URU","Peñarol"),
 (1966,"URU","Peñarol","ARG","River"),(1967,"ARG","Racing","URU","Nacional"),
 (1968,"ARG","Estudiantes","BRA","Palmeiras"),(1969,"ARG","Estudiantes","URU","Nacional"),
 (1970,"ARG","Estudiantes","URU","Peñarol"),(1971,"URU","Nacional","ARG","Estudiantes"),
 (1972,"ARG","Independiente","PER","Universitario"),(1973,"ARG","Independiente","CHI","Colo-Colo"),
 (1974,"ARG","Independiente","BRA","São Paulo"),(1975,"ARG","Independiente","CHI","Unión Española"),
 (1976,"BRA","Cruzeiro","ARG","River"),(1977,"ARG","Boca","BRA","Cruzeiro"),
 (1978,"ARG","Boca","COL","Deportivo Cali"),(1979,"PAR","Olimpia","ARG","Boca"),
 (1980,"URU","Nacional","BRA","Internacional"),(1981,"BRA","Flamengo","CHI","Cobreloa"),
 (1982,"URU","Peñarol","CHI","Cobreloa"),(1983,"BRA","Grêmio","URU","Peñarol"),
 (1984,"ARG","Independiente","BRA","Grêmio"),(1985,"ARG","Argentinos Juniors","COL","América de Cali"),
 (1986,"ARG","River","COL","América de Cali"),(1987,"URU","Peñarol","COL","América de Cali"),
 (1988,"URU","Nacional","ARG","Newell's"),(1989,"COL","Atlético Nacional","PAR","Olimpia"),
 (1990,"PAR","Olimpia","ECU","Barcelona"),(1991,"CHI","Colo-Colo","PAR","Olimpia"),
 (1992,"BRA","São Paulo","ARG","Newell's"),(1993,"BRA","São Paulo","CHI","U. Católica"),
 (1994,"ARG","Vélez","BRA","São Paulo"),(1995,"BRA","Grêmio","COL","Atlético Nacional"),
 (1996,"ARG","River","COL","América de Cali"),(1997,"BRA","Cruzeiro","PER","Sporting Cristal"),
 (1998,"BRA","Vasco","ECU","Barcelona"),(1999,"BRA","Palmeiras","COL","Deportivo Cali"),
 (2000,"ARG","Boca","BRA","Palmeiras"),(2001,"ARG","Boca","MEX","Cruz Azul"),
 (2002,"PAR","Olimpia","BRA","São Caetano"),(2003,"ARG","Boca","BRA","Santos"),
 (2004,"COL","Once Caldas","ARG","Boca"),(2005,"BRA","São Paulo","BRA","Athletico"),
 (2006,"BRA","Internacional","BRA","São Paulo"),(2007,"ARG","Boca","BRA","Grêmio"),
 (2008,"ECU","LDU","BRA","Fluminense"),(2009,"ARG","Estudiantes","BRA","Cruzeiro"),
 (2010,"BRA","Internacional","MEX","Chivas"),(2011,"BRA","Santos","URU","Peñarol"),
 (2012,"BRA","Corinthians","ARG","Boca"),(2013,"BRA","Atlético-MG","PAR","Olimpia"),
 (2014,"ARG","San Lorenzo","PAR","Nacional (PAR)"),(2015,"ARG","River","MEX","Tigres"),
 (2016,"COL","Atlético Nacional","ECU","Independiente del Valle"),(2017,"BRA","Grêmio","ARG","Lanús"),
 (2018,"ARG","River","ARG","Boca"),(2019,"BRA","Flamengo","ARG","River"),
 (2020,"BRA","Palmeiras","BRA","Santos"),(2021,"BRA","Palmeiras","BRA","Flamengo"),
 (2022,"BRA","Flamengo","BRA","Athletico"),(2023,"BRA","Fluminense","ARG","Boca"),
 (2024,"BRA","Botafogo","BRA","Atlético-MG"),(2025,"BRA","Flamengo","BRA","Palmeiras"),
 (2026,"BRA","Palmeiras","ARG","Estudiantes"),
]
CAMPEAO = {a: p for a, p, *_ in FINAIS}


def acumulado():
    c = {"ARG": 0, "BRA": 0, "URU": 0}; out = []
    for a, p, *_ in FINAIS:
        if p in c: c[p] += 1
        out.append((a, dict(c)))
    return out


def finais_stats(pais, a0, a1, sem_internas=False):
    t = v = 0
    for a, pc, _, pv, _ in FINAIS:
        if not (a0 <= a <= a1): continue
        if sem_internas and pc == pv == pais: continue
        t += pc == pais; v += pv == pais
    return t, v


if __name__ == "__main__":
    ac = acumulado(); print(ac[-1], [x for x in ac if x[0] in (1964, 1986, 2017, 2018, 2025)])
    for lab, a, b in [("tudo", 1960, 2026), ("1960-87", 1960, 1987), ("1988+", 1988, 2026), ("2012+", 2012, 2026)]:
        print(lab, "ARG", finais_stats("ARG", a, b, True), "BRA", finais_stats("BRA", a, b, True), "| com internas ARG", finais_stats("ARG", a, b), "BRA", finais_stats("BRA", a, b))
    h = [(a, pc) for a, pc, _, pv, _ in FINAIS if {pc, pv} == {"ARG", "BRA"}]
    print(len(h), sum(p == "ARG" for _, p in h), sum(p == "BRA" for _, p in h), [a for a, p in h if a >= 2012])
    for a0, a1 in [(1960, 1987), (1988, 1999), (2000, 2016), (2017, 2026)]:
        s = [CAMPEAO[y] for y in range(a0, a1 + 1)]; print(a0, a1, s.count("BRA"), s.count("ARG"), len(s) - s.count("BRA") - s.count("ARG"))
