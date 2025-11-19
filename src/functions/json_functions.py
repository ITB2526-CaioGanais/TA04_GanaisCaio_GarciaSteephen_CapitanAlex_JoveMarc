"""
json_functions.py
Funcions per guardar incidències en format JSON
TA04 - Llenguatge de Marques
"""

import json
import os
import xml.etree.ElementTree as ET


class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'


def xml_a_dict(incidencia):
    """
    Converteix un element XML d'incidència a un diccionari

    Args:
        incidencia: Element XML amb la incidència

    Returns:
        dict: Diccionari amb les dades de la incidència
    """
    return {
        'id': incidencia.get('id', ''),
        'marca_temporal': incidencia.find('marca_temporal').text or '',
        'nom_usuari': incidencia.find('nom_usuari').text or '',
        'dades_contacte': incidencia.find('dades_contacte').text or '',
        'data_deteccio': incidencia.find('data_deteccio').text or '',
        'hora_deteccio': incidencia.find('hora_deteccio').text or '',
        'tipus_equip': incidencia.find('tipus_equip').text or '',
        'identificador_dispositiu': incidencia.find('identificador_dispositiu').text or '',
        'ubicacio': incidencia.find('ubicacio').text or '',
        'descripcio': incidencia.find('descripcio').text or '',
        'observacions': incidencia.find('observacions').text or '',
        'prioritat': incidencia.find('prioritat').text or '',
        'requereix_manteniment_previ': incidencia.find('requereix_manteniment_previ').text or '',
        'necessita_professional': incidencia.find('necessita_professional').text or ''
    }


def llegir_xml_per_json(fitxer_xml):
    """
    Llegeix el fitxer XML i retorna una llista d'incidències com a diccionaris

    Args:
        fitxer_xml: Ruta del fitxer XML

    Returns:
        list: Llista de diccionaris amb les incidències
    """
    try:
        tree = ET.parse(fitxer_xml)
        root = tree.getroot()

        incidencies = []
        for inc in root.findall('incidencia'):
            incidencies.append(xml_a_dict(inc))

        return incidencies

    except FileNotFoundError:
        print(f"{Colors.RED}❌ Error: No s'ha trobat el fitxer {fitxer_xml}{Colors.END}")
        return None
    except Exception as e:
        print(f"{Colors.RED}❌ Error llegint XML: {str(e)}{Colors.END}")
        return None


def llegir_json(fitxer_json):
    """
    Llegeix el fitxer JSON existent

    Args:
        fitxer_json: Ruta del fitxer JSON

    Returns:
        list: Llista d'incidències existents o llista buida si no existeix
    """
    try:
        with open(fitxer_json, 'r', encoding='utf-8') as f:
            dades = json.load(f)
            return dades.get('incidencies', [])
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"{Colors.YELLOW}⚠️  El fitxer JSON existeix però està corrupte{Colors.END}")
        return []
    except Exception as e:
        print(f"{Colors.RED}❌ Error llegint JSON: {str(e)}{Colors.END}")
        return []


def guardar_json(incidencies, fitxer_json):
    """
    Guarda les incidències en format JSON

    Args:
        incidencies: Llista d'incidències
        fitxer_json: Ruta del fitxer JSON de sortida

    Returns:
        bool: True si s'ha guardat correctament
    """
    try:
        dades = {
            'incidencies': incidencies,
            'total': len(incidencies)
        }

        with open(fitxer_json, 'w', encoding='utf-8') as f:
            json.dump(dades, f, ensure_ascii=False, indent=2)

        return True

    except Exception as e:
        print(f"{Colors.RED}❌ Error guardant JSON: {str(e)}{Colors.END}")
        return False


def fusionar_incidencies(existents, noves):
    """
    Fusiona incidències existents amb les noves, evitant duplicats per ID

    Args:
        existents: Llista d'incidències existents
        noves: Llista d'incidències noves

    Returns:
        tuple: (llista fusionada, nombre de noves afegides, nombre de duplicats)
    """
    # Crear un diccionari amb les existents per ID
    dict_existents = {inc['id']: inc for inc in existents}

    noves_afegides = 0
    duplicats = 0

    # Afegir les noves que no existeixin
    for inc in noves:
        if inc['id'] not in dict_existents:
            dict_existents[inc['id']] = inc
            noves_afegides += 1
        else:
            duplicats += 1

    # Convertir de nou a llista i ordenar per ID
    resultat = list(dict_existents.values())
    resultat.sort(key=lambda x: int(x['id']))

    return resultat, noves_afegides, duplicats


def mostrar_menu_json():
    """
    Mostra el menú d'opcions per guardar JSON
    """
    print(f"\n{Colors.BOLD}{Colors.YELLOW}⚠️  El fitxer JSON ja existeix!{Colors.END}")
    print(f"\n{Colors.BOLD}Què vols fer?{Colors.END}")
    print(f"  {Colors.CYAN}[1]{Colors.END} Sobreescriure'l (esborra tot i escriu de nou)")
    print(f"  {Colors.CYAN}[2]{Colors.END} Afegir només les noves incidències (evita duplicats)")
    print(f"  {Colors.CYAN}[0]{Colors.END} Cancel·lar")
    print()


def processar_i_guardar_json(fitxer_xml, fitxer_json):
    """
    Processa el XML i guarda les dades en JSON amb gestió de duplicats

    Args:
        fitxer_xml: Ruta del fitxer XML d'entrada
        fitxer_json: Ruta del fitxer JSON de sortida
    """
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'═' * 60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}📄 EXPORTACIÓ A JSON{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'═' * 60}{Colors.END}\n")

    # Llegir incidències del XML
    print(f"📖 Llegint dades del XML...")
    incidencies_noves = llegir_xml_per_json(fitxer_xml)

    if not incidencies_noves:
        print(f"{Colors.RED}❌ No s'han pogut llegir les incidències del XML{Colors.END}")
        return False

    print(f"{Colors.GREEN}✅ S'han llegit {len(incidencies_noves)} incidències del XML{Colors.END}")

    # Comprovar si el fitxer JSON ja existeix
    if os.path.exists(fitxer_json):
        mostrar_menu_json()
        opcio = input(f"{Colors.BOLD}Tria una opció: {Colors.END}").strip()

        if opcio == '1':
            # Sobreescriure
            print(f"\n♻️  Sobreescrivint el fitxer JSON...")
            if guardar_json(incidencies_noves, fitxer_json):
                print(f"{Colors.GREEN}✅ Fitxer JSON sobreescrit correctament!{Colors.END}")
                print(f"{Colors.CYAN}📊 Total incidències: {len(incidencies_noves)}{Colors.END}")
                print(f"{Colors.CYAN}📁 Fitxer: {fitxer_json}{Colors.END}")
                return True
            else:
                return False

        elif opcio == '2':
            # Afegir noves (fusionar)
            print(f"\n🔄 Fusionant incidències...")
            incidencies_existents = llegir_json(fitxer_json)
            print(f"📊 Incidències existents: {len(incidencies_existents)}")

            fusionades, noves_afegides, duplicats = fusionar_incidencies(
                incidencies_existents,
                incidencies_noves
            )

            if guardar_json(fusionades, fitxer_json):
                print(f"{Colors.GREEN}✅ Fitxer JSON actualitzat correctament!{Colors.END}")
                print(f"\n{Colors.BOLD}Resum de la fusió:{Colors.END}")
                print(f"  {Colors.GREEN}➕ Noves afegides: {noves_afegides}{Colors.END}")
                print(f"  {Colors.YELLOW}⚠️  Duplicats omesos: {duplicats}{Colors.END}")
                print(f"  {Colors.CYAN}📊 Total final: {len(fusionades)}{Colors.END}")
                print(f"  {Colors.CYAN}📁 Fitxer: {fitxer_json}{Colors.END}")
                return True
            else:
                return False

        elif opcio == '0':
            print(f"{Colors.YELLOW}❌ Operació cancel·lada{Colors.END}")
            return False
        else:
            print(f"{Colors.RED}❌ Opció no vàlida{Colors.END}")
            return False

    else:
        # El fitxer no existeix, crear-lo directament
        print(f"\n💾 Creant nou fitxer JSON...")
        if guardar_json(incidencies_noves, fitxer_json):
            print(f"{Colors.GREEN}✅ Fitxer JSON creat correctament!{Colors.END}")
            print(f"{Colors.CYAN}📊 Total incidències: {len(incidencies_noves)}{Colors.END}")
            print(f"{Colors.CYAN}📁 Fitxer: {fitxer_json}{Colors.END}")
            return True
        else:
            return False