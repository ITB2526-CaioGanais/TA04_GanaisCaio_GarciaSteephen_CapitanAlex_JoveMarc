"""
funcions.py
Funcions per convertir incidències de CSV a XML
TA04 - Llenguatge de Marques
"""

import csv
import xml.etree.ElementTree as ET
from xml.dom import minidom


def llegir_csv(fitxer_csv):
    """
    Llegeix el fitxer CSV i retorna les dades

    Args:
        fitxer_csv: Ruta del fitxer CSV d'entrada

    Returns:
        list: Llista de diccionaris amb les incidènciees
    """
    incidencies = []

    try:
        with open(fitxer_csv, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                incidencies.append(row)

        print(f"✅ CSV llegit correctament")
        print(f"📊 Total incidències llegides: {len(incidencies)}")
        return incidencies

    except FileNotFoundError:
        print(f"❌ Error: No s'ha trobat el fitxer {fitxer_csv}")
        return None
    except Exception as e:
        print(f"❌ Error llegint el CSV: {str(e)}")
        return None


def crear_element_incidencia(parent, incidencia, id_num):
    """
    Crea un element <incidencia> amb tots els seus fills

    Args:
        parent: Element pare on afegir la incidència
        incidencia: Diccionari amb les dades de la incidència
        id_num: Número identificador de la incidència
    """
    # Crear element incidència amb ID
    inc_element = ET.SubElement(parent, 'incidencia', id=str(id_num))

    # Marca temporal
    marca = ET.SubElement(inc_element, 'marca_temporal')
    marca.text = incidencia.get('Marca temporal', '').strip()

    # Nom usuari
    nom = ET.SubElement(inc_element, 'nom_usuari')
    nom.text = incidencia.get("Nom de l'usuari", '').strip()

    # Dades de contacte
    contacte = ET.SubElement(inc_element, 'dades_contacte')
    contacte.text = incidencia.get("Dades de contacte (Telèfon, Correu Electrònic, Fax...)", '').strip()

    # Data detecció
    data_deteccio = ET.SubElement(inc_element, 'data_deteccio')
    data_deteccio.text = incidencia.get('Data de detecció de la incidència', '').strip()

    # Hora detecció
    hora_deteccio = ET.SubElement(inc_element, 'hora_deteccio')
    hora_deteccio.text = incidencia.get('Hora de detecció de la incidència', '').strip()

    # Tipus d'equip
    tipus_equip = ET.SubElement(inc_element, 'tipus_equip')
    tipus_equip.text = incidencia.get("Tipus d'Equip", '').strip()

    # Identificador del dispositiu
    identificador = ET.SubElement(inc_element, 'identificador_dispositiu')
    identificador.text = incidencia.get('Identificador del dispositiu', '').strip()

    # Ubicació
    ubicacio = ET.SubElement(inc_element, 'ubicacio')
    ubicacio.text = incidencia.get('Ubicació de la incidència:', '').strip()

    # Descripció
    descripcio = ET.SubElement(inc_element, 'descripcio')
    descripcio.text = incidencia.get('Descripció de la incidència', '').strip()

    # Observacions
    observacions = ET.SubElement(inc_element, 'observacions')
    observacions.text = incidencia.get('Observacions addicionals:', '').strip()

    # Prioritat
    prioritat = ET.SubElement(inc_element, 'prioritat')
    prioritat.text = incidencia.get('Prioritat de la incidència', '').strip()

    # Requereix manteniment previ
    manteniment = ET.SubElement(inc_element, 'requereix_manteniment_previ')
    manteniment.text = incidencia.get('Requereix manteniment previ?', '').strip()

    # Necessita professional
    professional = ET.SubElement(inc_element, 'necessita_professional')
    professional.text = incidencia.get('Es necessita un professional per resoldre la incidència?', '').strip()


def convertir_a_xml(incidencies):
    """
    Converteix la llista d'incidències a un arbre XML

    Args:
        incidencies: Llista de diccionaris amb les incidències

    Returns:
        Element: Arbre XML amb totes les incidències
    """
    # Crear l'element arrel
    root = ET.Element('incidencies')

    # Processar cada incidència
    for i, incidencia in enumerate(incidencies, start=1):
        crear_element_incidencia(root, incidencia, i)

    print(f"✅ Arbre XML creat correctament")
    print(f"📊 Total incidències processades: {len(incidencies)}")

    return root


def guardar_xml(root, fitxer_xml):
    """
    Guarda l'arbre XML en un fitxer amb format llegible

    Args:
        root: Element arrel de l'arbre XML
        fitxer_xml: Ruta del fitxer XML de sortida

    Returns:
        bool: True si s'ha guardat correctament, False altrament
    """
    try:
        xml_str = minidom.parseString(
            ET.tostring(root, encoding='utf-8')
        ).toprettyxml(indent="  ", encoding='utf-8')

        with open(fitxer_xml, 'wb') as f:
            f.write(xml_str)

        print(f"✅ XML guardat correctament")
        print(f"📁 Fitxer generat: {fitxer_xml}")
        return True

    except Exception as e:
        print(f"❌ Error guardant el XML: {str(e)}")
        return False


def validar_xml(fitxer_xml):

    try:
        tree = ET.parse(fitxer_xml)
        root = tree.getroot()
        num_incidencies = len(root.findall('incidencia'))

        print(f"✅ XML vàlid!")
        print(f"📊 Nombre d'incidències al XML: {num_incidencies}")
        return True

    except ET.ParseError as e:
        print(f"❌ Error de validació XML: {str(e)}")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False


def mostrar_consells():
    """
    Mostra consells per treballar amb el fitxer XML generat
    """
    print("\n💡 Consells:")
    print("   • Obre el fitxer XML amb Firefox per veure'l millor")
    print("   • A PyCharm: Code > Reformat Code (Ctrl+Alt+L)")
    print("   • A PyCharm: Code > Folding > Collapse all")