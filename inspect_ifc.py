import ifcopenshell
import ifcopenshell.util.element as ue

###--------------------- Går igenom existerande planbestämmelser------------------###
def inspect_ifc(m):
    for el in m.by_type("IfcCivilElement") + m.by_type("IfcGeographicElement"):
        print("Attribut:", el.get_info())                     # alla attribut som dict
        print("Egenskaper:", ue.get_psets(el))                  # egenskaperna
        for rep in el.Representation.Representations:
            print("Shape representation:", rep.RepresentationType)
        #print(m.get_inverse(el))                 # vem pekar på mig? (relationerna)
        #print(m.traverse(el.Representation))     # allt geometrin består av

def count_bestammelsetyp(m):
    unique = {}   # (kategori, formulering) -> [antal, namn på första objektet]

    for el in m.by_type("IfcCivilElement") + m.by_type("IfcGeographicElement"):
        prop = ifcopenshell.util.element.get_psets(el).get("Pset_DetaljplanBestammelse", {})
        bestammelsetyp = prop.get("FeatureTyp") or "(saknas)"
        cat = prop.get("Kategori") or "(saknas)"
        undercat = (prop.get("Underkategori") or "(saknas)").strip()
        key = (bestammelsetyp, cat, undercat)

        if key not in unique:
            unique[key] = 0       # if we have not seen it before, 0 = counter value
        unique[key] += 1                  # add count

    print("Antal  [Bestämmelsetyp]  Kategori  [Underkategori]")
    print("-" * 78)
    tot_antal = 0
    for key in sorted(unique):
        antal = unique[key]
        tot_antal += antal
        bestammelsetyp, kategori, underkategori = key
        print(f"{antal:5} [{bestammelsetyp}] {kategori}  [{underkategori}]")
    print(unique)
    print("Totalt antal olika kategorier av bestämmelser:", len(unique))
    print("Totalt antal planbestämmelser:", tot_antal)

def count_bestammelsenamn(m):
    unique2 = {}   # name : antal

    for el in m.by_type("IfcCivilElement") + m.by_type("IfcGeographicElement"):
        name = el.Name
        key = name

        if key not in unique2:
            unique2[key] = 0       # if we have not seen it before, 0 = counter value
        unique2[key] += 1                  # add count

    print("Antal  [Namn]")
    print("-" * 78)
    tot_antal = 0
    for key in sorted(unique2):
        antal = unique2[key]
        tot_antal += antal
        name = key
        print(f"{antal:5} [{name}]")

if __name__ == "__main__":
    m = ifcopenshell.open("models/Detaljplan 2013-01783_transparent.ifc")
    inspect_ifc(m)
    count_bestammelsetyp(m)
    count_bestammelsenamn(m)