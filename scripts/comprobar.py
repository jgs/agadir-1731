"""Repite las cuentas del informe. Solo necesita Python 3."""
import csv, datetime, math, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def distancia_km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (*a, *b))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))


with open(RAIZ / "datos/testigos.csv", encoding="utf-8") as f:
    lugares = {r["lugar"]: (float(r["lat"]), float(r["lon"])) for r in csv.DictReader(f)}

print("Distancias desde Agadir:")
for nombre, punto in lugares.items():
    print(f"  {nombre}: {distancia_km(lugares['Agadir'], punto):.0f} km")
cadiz, algarve = lugares["Sancti Petri (Cádiz)"], lugares["Algarve"]
print(f"Sancti Petri - Albufeira: {distancia_km(cadiz, algarve):.0f} km")

dias = "lunes martes miércoles jueves viernes sábado domingo".split()
print("7-2-1731 fue", dias[datetime.date(1731, 2, 7).weekday()])
for dia, mes in ((18, 2), (1, 3)):
    d = datetime.date(1731, mes, dia) + datetime.timedelta(days=11)
    print(f"{dia}-{mes} en el calendario inglés = {d.day}-{d.month}-1731")
print("De Raynal a la revista de 1822:", 1822 - 1780, "años")

rotos = []
for md in RAIZ.glob("*.md"):
    for enlace in re.findall(r"\]\(([^)]+)\)", md.read_text(encoding="utf-8")):
        if not enlace.startswith("http") and not (RAIZ / enlace.split("?")[0]).exists():
            rotos.append(f"{md.name}: {enlace}")
print("Enlaces internos rotos:", rotos or "ninguno")
sys.exit(bool(rotos))
