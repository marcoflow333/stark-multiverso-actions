# STARK MULTIVERSO
# Sistema de gestión de héroes

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"]
}


def obtener_heroes(universo):
    """Devuelve los héroes de un universo."""
    return universos.get(universo, [])


def contar_heroes(universo):
    return len(obtener_heroes(universo))


def agregar_heroe(universo, heroe):
    """Incorpora un héroe a un universo."""
    if universo not in universos:
        universos[universo] = []

    if heroe not in universos[universo]:
        universos[universo].append(heroe)

    return universos[universo]


def existe_heroe(universo, heroe):
    """Comprueba si un héroe existe en un universo."""
    return heroe in obtener_heroes(universo)


if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")

    for nombre in universos:
        print(f"{nombre}: {contar_heroes(nombre)} héroes")


def transferir_heroe(origen, destino, heroe):
    """Transfiere un héroe de un universo a otro."""

    if origen not in universos or destino not in universos:
        return False

    if origen == destino:
        return False

    if heroe not in universos[origen]:
        return False

    if heroe in universos[destino]:
        return False

    universos[origen].remove(heroe)
    universos[destino].append(heroe)

    return True
