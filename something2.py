import os
import xml.etree.ElementTree as ET

def leer_carpeta_xml(carpeta_xml):
    corpus = {}

    for archivo in sorted(os.listdir(carpeta_xml)):
        if not archivo.lower().endswith(".xml"):
            continue

        ruta_xml = os.path.join(carpeta_xml, archivo)

        tree = ET.parse(ruta_xml)
        root = tree.getroot()

        # Namespace automático
        ns_uri = root.tag.split("}")[0].strip("{")
        ns = {"ns": ns_uri}

        corpus[archivo] = {}

        for textline in root.findall(".//ns:TextLine", ns):

            line_id = textline.attrib.get("id")
            if not line_id:
                continue

            # Coordenadas
            coords_el = textline.find("ns:Coords", ns)
            coords = []
            if coords_el is not None:
                coords = [
                    tuple(map(int, p.split(",")))
                    for p in coords_el.attrib.get("points", "").split()
                ]

            # Unicode
            unicode_el = textline.find(".//ns:Unicode", ns)
            texto = unicode_el.text if unicode_el is not None else ""

            corpus[archivo][line_id] = {
                "coords": coords,
                "unicode": texto
            }

    return corpus

carpeta = "curisva_xml"
dataset = leer_carpeta_xml(carpeta)

# Ver archivos cargados
print(dataset.keys())

# Ver todo un archivo
print(dataset["0001_AGN_Civil_vol1104_exp7_f2.xml"])

# Acceder a una TextLine específica
print(dataset["0001_AGN_Civil_vol1104_exp7_f2.xml"]["tr_1_tl_36"])