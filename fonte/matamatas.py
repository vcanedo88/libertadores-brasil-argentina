"""Mata-matas Brasil x Argentina na Libertadores, 1960-2026.
Critério: confrontos eliminatórios diretos (ida e volta, jogo único, desempate ou chave de 2 times), incluindo
preliminares e finais; exclui grupos de 3+ times (inclusive as semifinais em grupo de 1966-87).
Fontes: Wikipedia (páginas de cada edição; 2025-26 final stages) e RSSSF (tabelas por edição, citadas pela Wikipedia)."""
# (ano, fase, clube brasileiro, clube argentino, vencedor 'BR'/'AR', detalhe)
MM = [
 (1960, "1ª fase", "Bahia", "San Lorenzo", "AR", ""),
 (1961, "1ª fase", "Palmeiras", "Independiente", "BR", "3-0 no agregado"),
 (1963, "Final", "Santos", "Boca", "BR", "3-2 e 2-1"),
 (1964, "Semifinal", "Santos", "Independiente", "AR", "chave de 2 times"),
 (1968, "Final", "Palmeiras", "Estudiantes", "AR", "desempate 0-2"),
 (1974, "Final", "São Paulo", "Independiente", "AR", "desempate 0-1"),
 (1976, "Final", "Cruzeiro", "River", "BR", "desempate 3-2"),
 (1977, "Final", "Cruzeiro", "Boca", "AR", "pênaltis no desempate"),
 (1984, "Final", "Grêmio", "Independiente", "AR", ""),
 (1988, "Oitavas", "Guarani", "San Lorenzo", "AR", "1-2"),
 (1991, "Oitavas", "Corinthians", "Boca", "AR", "2-4"),
 (1991, "Quartas", "Flamengo", "Boca", "AR", "2-4"),
 (1992, "Final", "São Paulo", "Newell's", "BR", "pênaltis"),
 (1993, "Oitavas", "São Paulo", "Newell's", "BR", "4-2"),
 (1994, "Final", "São Paulo", "Vélez", "AR", "pênaltis"),
 (1998, "Semifinal", "Vasco", "River", "BR", "2-1"),
 (1999, "Semifinal", "Palmeiras", "River", "BR", "3-1"),
 (2000, "Oitavas", "Corinthians", "Rosario Central", "BR", "pênaltis"),
 (2000, "Final", "Palmeiras", "Boca", "AR", "pênaltis"),
 (2001, "Quartas", "Vasco", "Boca", "AR", "0-4"),
 (2001, "Semifinal", "Palmeiras", "Boca", "AR", "pênaltis"),
 (2002, "Oitavas", "Grêmio", "River", "BR", "6-1"),
 (2003, "Oitavas", "Paysandu", "Boca", "AR", "3-4"),
 (2003, "Oitavas", "Corinthians", "River", "AR", "2-4"),
 (2003, "Final", "Santos", "Boca", "AR", "1-5"),
 (2004, "Repescagem", "São Caetano", "Independiente", "BR", "jogo único, pênaltis"),
 (2004, "Oitavas", "São Paulo", "Rosario Central", "BR", "pênaltis"),
 (2004, "Quartas", "São Caetano", "Boca", "AR", "pênaltis"),
 (2005, "Semifinal", "São Paulo", "River", "BR", "5-2"),
 (2006, "Oitavas", "Goiás", "Estudiantes", "AR", "3-3, pênaltis"),
 (2006, "Oitavas", "Corinthians", "River", "AR", "3-6"),
 (2006, "Quartas", "São Paulo", "Estudiantes", "BR", "pênaltis"),
 (2007, "Final", "Grêmio", "Boca", "AR", "0-5"),
 (2008, "Oitavas", "Cruzeiro", "Boca", "AR", "2-4"),
 (2008, "Semifinal", "Fluminense", "Boca", "BR", "5-3"),
 (2009, "Final", "Cruzeiro", "Estudiantes", "AR", "1-2"),
 (2010, "Oitavas", "Internacional", "Banfield", "BR", "gol fora"),
 (2010, "Quartas", "Internacional", "Estudiantes", "BR", "gol fora"),
 (2012, "Oitavas", "Vasco", "Lanús", "BR", "pênaltis"),
 (2012, "Quartas", "Santos", "Vélez", "BR", "pênaltis"),
 (2012, "Quartas", "Fluminense", "Boca", "AR", "1-2"),
 (2012, "Final", "Corinthians", "Boca", "BR", "3-1"),
 (2013, "Oitavas", "Corinthians", "Boca", "AR", "1-2"),
 (2013, "Semifinal", "Atlético-MG", "Newell's", "BR", "pênaltis"),
 (2014, "Oitavas", "Grêmio", "San Lorenzo", "AR", "pênaltis"),
 (2014, "Quartas", "Cruzeiro", "San Lorenzo", "AR", "1-2"),
 (2015, "Quartas", "Cruzeiro", "River", "AR", "1-3"),
 (2016, "Oitavas", "Atlético-MG", "Racing", "BR", "2-1"),
 (2016, "Oitavas", "Grêmio", "Rosario Central", "AR", "0-4"),
 (2017, "Oitavas", "Grêmio", "Godoy Cruz", "BR", "3-1"),
 (2017, "Final", "Grêmio", "Lanús", "BR", "3-1"),
 (2018, "Oitavas", "Grêmio", "Estudiantes", "BR", "pênaltis"),
 (2018, "Oitavas", "Santos", "Independiente", "AR", "W.O. no 1º jogo"),
 (2018, "Quartas", "Grêmio", "Atlético Tucumán", "BR", "6-0"),
 (2018, "Quartas", "Cruzeiro", "Boca", "AR", "1-3"),
 (2018, "Semifinal", "Grêmio", "River", "AR", "2-2, gol fora"),
 (2018, "Semifinal", "Palmeiras", "Boca", "AR", "2-4"),
 (2019, "Preliminar", "São Paulo", "Talleres", "AR", "0-2"),
 (2019, "Oitavas", "Cruzeiro", "River", "AR", "pênaltis"),
 (2019, "Oitavas", "Palmeiras", "Godoy Cruz", "BR", "6-2"),
 (2019, "Oitavas", "Athletico", "Boca", "AR", "0-3"),
 (2019, "Final", "Flamengo", "River", "BR", "2-1"),
 (2020, "Oitavas", "Athletico", "River", "AR", "1-2"),
 (2020, "Oitavas", "Flamengo", "Racing", "AR", "pênaltis"),
 (2020, "Oitavas", "Internacional", "Boca", "AR", "pênaltis"),
 (2020, "Semifinal", "Palmeiras", "River", "BR", "3-2"),
 (2020, "Semifinal", "Santos", "Boca", "BR", "3-0"),
 (2021, "Preliminar", "Santos", "San Lorenzo", "BR", "5-3"),
 (2021, "Oitavas", "São Paulo", "Racing", "BR", "4-2"),
 (2021, "Oitavas", "Atlético-MG", "Boca", "BR", "pênaltis"),
 (2021, "Oitavas", "Flamengo", "Defensa y Justicia", "BR", "5-1"),
 (2021, "Quartas", "Atlético-MG", "River", "BR", "4-0"),
 (2022, "Oitavas", "Corinthians", "Boca", "BR", "pênaltis"),
 (2022, "Oitavas", "Fortaleza", "Estudiantes", "AR", "1-4"),
 (2022, "Quartas", "Athletico", "Estudiantes", "BR", "1-0"),
 (2022, "Semifinal", "Flamengo", "Vélez", "BR", "6-1"),
 (2023, "Oitavas", "Fluminense", "Argentinos Juniors", "BR", "3-1"),
 (2023, "Oitavas", "Internacional", "River", "BR", "pênaltis"),
 (2023, "Semifinal", "Palmeiras", "Boca", "AR", "pênaltis"),
 (2023, "Final", "Fluminense", "Boca", "BR", "2-1"),
 (2024, "Oitavas", "Atlético-MG", "San Lorenzo", "BR", "2-1"),
 (2024, "Semifinal", "Atlético-MG", "River", "BR", "3-0"),
 (2025, "Oitavas", "Fortaleza", "Vélez", "AR", "0-2"),
 (2025, "Quartas", "Flamengo", "Estudiantes", "BR", "pênaltis"),
 (2025, "Quartas", "Palmeiras", "River", "BR", "5-2"),
 (2025, "Semifinal", "Flamengo", "Racing", "BR", "1-0"),
 (2026, "Oitavas", "Fluminense", "Independiente Rivadavia", "BR", "pênaltis"),
 (2026, "Oitavas", "Corinthians", "Rosario Central", "BR", "1-0"),
 (2026, "Quartas", "Corinthians", "Estudiantes", "AR", "1-2"),
 (2026, "Quartas", "Fluminense", "Platense", "BR", "3-2"),
 (2026, "Semifinal", "Flamengo", "Estudiantes", "AR", "pênaltis"),
 (2026, "Final", "Palmeiras", "Estudiantes", "BR", "1-0"),
]
if __name__ == "__main__":
    tot = len(MM); br = sum(m[4] == "BR" for m in MM); print("total", tot, "BR", br, "AR", tot - br)
    # até a final de 2019 (exclusive)
    antes = [m for m in MM if (m[0] < 2019) or (m[0] == 2019 and m[1] != "Final")]
    depois = [m for m in MM if m not in antes]
    for lab, l in (("antes final 2019", antes), ("desde final 2019", depois)):
        b = sum(m[4] == "BR" for m in l); print(lab, len(l), "BR", b, "AR", len(l) - b)
    for a0, a1 in ((1960, 1987), (1988, 1999), (2000, 2016), (2017, 2026)):
        l = [m for m in MM if a0 <= m[0] <= a1]; b = sum(m[4] == "BR" for m in l); print(a0, a1, "BR", b, "AR", len(l) - b)
    # acumulado e virada
    b = a = 0; virou = None
    for m in MM:
        b += m[4] == "BR"; a += m[4] == "AR"
        if b > a and virou is None: virou = (m[0], m[2], m[3], b, a)
        if b <= a: virou = None
    print("passou à frente em definitivo:", virou)
    ult = MM[-20:]; print("últimos 20: BR", sum(m[4] == "BR" for m in ult))
    print("maior vantagem AR:", max((sum(x[4]=="AR" for x in MM[:i+1]) - sum(x[4]=="BR" for x in MM[:i+1]), MM[i][0]) for i in range(len(MM))))
    print("finais", [(m[0], m[4]) for m in MM if m[1] == "Final"])
