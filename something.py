import xml.etree.ElementTree as ET
import os

def leer_xml_a_diccionario(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()

    filename = os.path.basename(xml_path)

    # Detectar namespace automáticamente
    ns_uri = root.tag.split("}")[0].strip("{")
    ns = {"ns": ns_uri}

    archivo_dict = {}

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

        archivo_dict[line_id] = {
            "coords": coords,
            "unicode": texto
        }

    return {filename: archivo_dict}


# ===== USO =====
xml_path = "curisva_xml/0001_AGN_Civil_vol1104_exp7_f2.xml"
resultado = leer_xml_a_diccionario(xml_path)

# Imprimir todo el archivo
print(resultado["0001_AGN_Civil_vol1104_exp7_f2.xml"])

# Ejemplo: acceder a una línea
print(resultado["0001_AGN_Civil_vol1104_exp7_f2.xml"]["tr_1_tl_36"])