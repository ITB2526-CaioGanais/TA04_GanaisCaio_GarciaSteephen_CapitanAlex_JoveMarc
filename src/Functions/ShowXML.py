"""
funcions_mostrar.py
Funcions per visualitzar incidències XML
TA04 - Llenguatge de Marques
"""

import xml.etree.ElementTree as ET


# Codis de colors ANSI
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


def llegir_xml(fitxer_xml):
    """
    Llegeix el fitxer XML i retorna l'arbre

    Args:
        fitxer_xml: Ruta del fitxer XML

    Returns:
        Element: Arrel de l'arbre XML o None si hi ha error
    """
    try:
        tree = ET.parse(fitxer_xml)
        root = tree.getroot()
        return root
    except FileNotFoundError:
        print(f"{Colors.RED}❌ Error: No s'ha trobat el fitxer {fitxer_xml}{Colors.END}")
        return None
    except ET.ParseError as e:
        print(f"{Colors.RED}❌ Error de parsing XML: {str(e)}{Colors.END}")
        return None


def obtenir_color_prioritat(prioritat):
    """
    Retorna el color ANSI segons la prioritat

    Args:
        prioritat: String amb la prioritat

    Returns:
        str: Codi de color ANSI
    """
    prioritat = prioritat.lower().strip()
    if prioritat in ['alta', 'high', 'urgent']:
        return Colors.RED
    elif prioritat in ['mitjana', 'medium', 'mitja']:
        return Colors.YELLOW
    elif prioritat in ['baixa', 'low']:
        return Colors.GREEN
    else:
        return Colors.CYAN


def mostrar_incidencia(incidencia):
    """
    Mostra una incidència de forma visual amb colors i format

    Args:
        incidencia: Element XML amb la incidència
    """
    # Obtenir dades de la incidència
    id_inc = incidencia.get('id', 'N/A')
    nom = incidencia.find('nom_usuari').text or 'No especificat'
    data = incidencia.find('data_deteccio').text or 'N/A'
    hora = incidencia.find('hora_deteccio').text or 'N/A'
    tipus_equip = incidencia.find('tipus_equip').text or 'No especificat'
    identificador = incidencia.find('identificador_dispositiu').text or 'No especificat'
    ubicacio = incidencia.find('ubicacio').text or 'No especificat'
    descripcio = incidencia.find('descripcio').text or 'Sense descripció'
    prioritat = incidencia.find('prioritat').text or 'No especificat'
    observacions = incidencia.find('observacions').text or 'Cap'
    manteniment = incidencia.find('requereix_manteniment_previ').text or 'N/A'
    professional = incidencia.find('necessita_professional').text or 'N/A'
    contacte = incidencia.find('dades_contacte').text or 'No especificat'

    # Color segons prioritat
    color_prioritat = obtenir_color_prioritat(prioritat)

    # Capçalera de la incidència
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'═' * 80}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}📋 INCIDÈNCIA #{id_inc}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'═' * 80}{Colors.END}\n")

    # Informació principal
    print(f"{Colors.BOLD}👤 Usuari:{Colors.END} {Colors.GREEN}{nom}{Colors.END}")
    print(f"{Colors.BOLD}📞 Contacte:{Colors.END} {contacte}")
    print(f"{Colors.BOLD}💻 Tipus d'equip:{Colors.END} {Colors.BLUE}{tipus_equip}{Colors.END}")
    print(f"{Colors.BOLD}🔖 ID dispositiu:{Colors.END} {identificador}")
    print(f"{Colors.BOLD}📍 Ubicació:{Colors.END} {Colors.CYAN}{ubicacio}{Colors.END}")
    print(f"{Colors.BOLD}📅 Data/Hora:{Colors.END} {data} a les {hora}")

    # Prioritat destacada
    print(f"\n{Colors.BOLD}🚨 Prioritat:{Colors.END} {color_prioritat}{Colors.BOLD}{prioritat.upper()}{Colors.END}")

    # Descripció
    print(f"\n{Colors.BOLD}📝 Descripció:{Colors.END}")
    print(f"   {Colors.YELLOW}{descripcio}{Colors.END}")

    # Observacions
    if observacions and observacions != 'Cap':
        print(f"\n{Colors.BOLD}💬 Observacions:{Colors.END}")
        print(f"   {observacions}")

    # Detalls tècnics
    print(f"\n{Colors.BOLD}🔧 Detalls tècnics:{Colors.END}")
    print(f"   • Requereix manteniment previ: {manteniment}")
    print(f"   • Necessita professional: {professional}")


def comptar_prioritats(root):
    """
    Compta les incidències per prioritat

    Args:
        root: Element arrel del XML

    Returns:
        dict: Diccionari amb el recompte per prioritat
    """
    incidencies = root.findall('incidencia')
    prioritats = {'alta': 0, 'mitjana': 0, 'baixa': 0, 'altres': 0}

    for inc in incidencies:
        prioritat = inc.find('prioritat').text or ''
        prioritat = prioritat.lower().strip()

        if prioritat in ['alta', 'high', 'urgent']:
            prioritats['alta'] += 1
        elif prioritat in ['mitjana', 'medium', 'mitja']:
            prioritats['mitjana'] += 1
        elif prioritat in ['baixa', 'low']:
            prioritats['baixa'] += 1
        else:
            prioritats['altres'] += 1

    return prioritats


def mostrar_resum(root):
    """
    Mostra un resum general de totes les incidències

    Args:
        root: Element arrel del XML
    """
    incidencies = root.findall('incidencia')
    total = len(incidencies)
    prioritats = comptar_prioritats(root)

    # Mostrar resum
    print(f"\n{Colors.BOLD}{Colors.HEADER}{'═' * 80}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}📊 RESUM GENERAL D'INCIDÈNCIES{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}{'═' * 80}{Colors.END}\n")

    print(f"{Colors.BOLD}Total d'incidències:{Colors.END} {Colors.CYAN}{total}{Colors.END}")
    print(f"\n{Colors.BOLD}Per prioritat:{Colors.END}")
    print(f"   {Colors.RED}🔴 Alta:{Colors.END} {prioritats['alta']}")
    print(f"   {Colors.YELLOW}🟡 Mitjana:{Colors.END} {prioritats['mitjana']}")
    print(f"   {Colors.GREEN}🟢 Baixa:{Colors.END} {prioritats['baixa']}")
    if prioritats['altres'] > 0:
        print(f"   ⚪ Altres: {prioritats['altres']}")


def mostrar_totes_incidencies(root):
    """
    Mostra totes les incidències una per una

    Args:
        root: Element arrel del XML
    """
    for incidencia in root.findall('incidencia'):
        mostrar_incidencia(incidencia)

    print(f"\n{Colors.GREEN}✅ S'han mostrat totes les incidències!{Colors.END}")


def mostrar_per_prioritat(root, prioritat_filtre):
    """
    Mostra només les incidències d'una prioritat específica

    Args:
        root: Element arrel del XML
        prioritat_filtre: 'alta', 'mitjana' o 'baixa'
    """
    incidencies = root.findall('incidencia')
    trobades = 0

    for inc in incidencies:
        prioritat = inc.find('prioritat').text or ''
        prioritat = prioritat.lower().strip()

        mostrar = False
        if prioritat_filtre == 'alta' and prioritat in ['alta', 'high', 'urgent']:
            mostrar = True
        elif prioritat_filtre == 'mitjana' and prioritat in ['mitjana', 'medium', 'mitja']:
            mostrar = True
        elif prioritat_filtre == 'baixa' and prioritat in ['baixa', 'low']:
            mostrar = True

        if mostrar:
            mostrar_incidencia(inc)
            trobades += 1

    if trobades == 0:
        print(f"\n{Colors.YELLOW}⚠️  No s'han trobat incidències amb prioritat {prioritat_filtre}{Colors.END}")
    else:
        print(f"\n{Colors.GREEN}✅ S'han mostrat {trobades} incidències amb prioritat {prioritat_filtre}!{Colors.END}")


def normalitzar_tipus_equip(tipus):
    """
    Normalitza el tipus d'equip per permetre variacions d'escriptura

    Args:
        tipus: String amb el tipus d'equip

    Returns:
        str: Tipus normalitzat o None si no coincideix
    """
    if not tipus:
        return None

    # Convertir a minúscules i eliminar espais
    tipus_lower = tipus.lower().strip()

    # Diccionari de normalització
    normalitzacions = {
        'ordinador': 'Ordinador',
        'pc': 'Ordinador',
        'computer': 'Ordinador',

        'portàtil': 'Portàtil',
        'portatil': 'Portàtil',
        'portátil': 'Portàtil',
        'laptop': 'Portàtil',

        'impressora': 'Impressora',
        'impresora': 'Impressora',
        'printer': 'Impressora',

        'servidor': 'Servidor',
        'server': 'Servidor',

        'monitor / pantalla': 'Monitor / Pantalla',
        'monitor/pantalla': 'Monitor / Pantalla',
        'monitor': 'Monitor / Pantalla',
        'pantalla': 'Monitor / Pantalla',
        'screen': 'Monitor / Pantalla',

        'projector': 'Projector',
        'proyector': 'Projector',

        'equip de so': 'Equip de so',
        'equip de só': 'Equip de so',
        'equipo de sonido': 'Equip de so',
        'altaveu': 'Equip de so',
        'altavoz': 'Equip de so',
        'audio': 'Equip de so'
    }

    return normalitzacions.get(tipus_lower, None)


def obtenir_tipus_equips(root):
    """
    Obté tots els tipus d'equips únics de les incidències
    Filtra només els tipus vàlids i agrupa la resta com 'Altres'
    Normalitza variacions d'escriptura

    Args:
        root: Element arrel del XML

    Returns:
        tuple: (llista de tipus vàlids, si hi ha altres)
    """
    # Tipus d'equips vàlids
    tipus_valids = [
        'Ordinador',
        'Portàtil',
        'Impressora',
        'Servidor',
        'Monitor / Pantalla',
        'Projector',
        'Equip de so'
    ]

    incidencies = root.findall('incidencia')
    tipus_trobats = set()
    hi_ha_altres = False

    for inc in incidencies:
        tipus = inc.find('tipus_equip').text
        if tipus and tipus.strip():
            # Intentar normalitzar
            tipus_normalitzat = normalitzar_tipus_equip(tipus)

            if tipus_normalitzat:
                tipus_trobats.add(tipus_normalitzat)
            else:
                hi_ha_altres = True

    # Ordenar segons l'ordre dels tipus vàlids
    tipus_ordenats = [t for t in tipus_valids if t in tipus_trobats]

    return tipus_ordenats, hi_ha_altres


def mostrar_menu_tipus_equip(root):
    """
    Mostra el menú de selecció de tipus d'equip

    Args:
        root: Element arrel del XML

    Returns:
        tuple: (llista de tipus, si hi ha altres) o (None, False) si error
    """
    tipus_equips, hi_ha_altres = obtenir_tipus_equips(root)

    if not tipus_equips and not hi_ha_altres:
        print(f"{Colors.RED}❌ No s'han trobat tipus d'equips{Colors.END}")
        return None, False

    print(f"\n{Colors.BOLD}Filtre per tipus d'equip:{Colors.END}")
    for i, tipus in enumerate(tipus_equips, 1):
        print(f"  {Colors.CYAN}[{i}]{Colors.END} {tipus}")

    if hi_ha_altres:
        print(f"  {Colors.YELLOW}[{len(tipus_equips) + 1}]{Colors.END} Altres")

    return tipus_equips, hi_ha_altres


def mostrar_per_tipus_equip(root, tipus_equip_filtre):
    """
    Mostra només les incidències d'un tipus d'equip específic
    Utilitza normalització per acceptar variacions d'escriptura

    Args:
        root: Element arrel del XML
        tipus_equip_filtre: Tipus d'equip a filtrar
    """
    incidencies = root.findall('incidencia')
    trobades = 0

    for inc in incidencies:
        tipus = inc.find('tipus_equip').text or ''
        tipus = tipus.strip()

        # Normalitzar el tipus per comparar
        tipus_normalitzat = normalitzar_tipus_equip(tipus)

        if tipus_normalitzat == tipus_equip_filtre:
            mostrar_incidencia(inc)
            trobades += 1

    if trobades == 0:
        print(f"\n{Colors.YELLOW}⚠️  No s'han trobat incidències amb el tipus d'equip '{tipus_equip_filtre}'{Colors.END}")
    else:
        print(f"\n{Colors.GREEN}✅ S'han mostrat {trobades} incidències amb tipus d'equip '{tipus_equip_filtre}'!{Colors.END}")


def mostrar_altres_tipus_equip(root):
    """
    Mostra les incidències amb tipus d'equip que no són vàlids
    Utilitza normalització per classificar correctament

    Args:
        root: Element arrel del XML
    """
    incidencies = root.findall('incidencia')
    trobades = 0

    for inc in incidencies:
        tipus = inc.find('tipus_equip').text or ''
        tipus = tipus.strip()

        # Si no es pot normalitzar, és "altres"
        tipus_normalitzat = normalitzar_tipus_equip(tipus)

        if tipus and not tipus_normalitzat:
            mostrar_incidencia(inc)
            trobades += 1

    if trobades == 0:
        print(f"\n{Colors.YELLOW}⚠️  No s'han trobat incidències amb altres tipus d'equips{Colors.END}")
    else:
        print(f"\n{Colors.GREEN}✅ S'han mostrat {trobades} incidències amb altres tipus d'equips!{Colors.END}")


def mostrar_menu():
    """
    Mostra el menú d'opcions
    """
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'─' * 80}{Colors.END}")
    print(f"{Colors.BOLD}Opcions:{Colors.END}")
    print(f"  {Colors.GREEN}[1]{Colors.END} Mostrar totes les incidències")
    print(f"  {Colors.GREEN}[2]{Colors.END} Mostrar només resum")
    print(f"  {Colors.GREEN}[3]{Colors.END} Mostrar incidències per prioritat")
    print(f"  {Colors.GREEN}[4]{Colors.END} Mostrar incidències per tipus d'equip")
    print(f"  {Colors.GREEN}[0]{Colors.END} Sortir")
    print(f"{Colors.BOLD}{Colors.CYAN}{'─' * 80}{Colors.END}")


def mostrar_menu_prioritat():
    """
    Mostra el menú de selecció de prioritat
    """
    print(f"\n{Colors.BOLD}Filtre per prioritat:{Colors.END}")
    print(f"  {Colors.RED}[1]{Colors.END} Alta")
    print(f"  {Colors.YELLOW}[2]{Colors.END} Mitjana")
    print(f"  {Colors.GREEN}[3]{Colors.END} Baixa")


def mostrar_capçalera():
    """
    Mostra la capçalera del programa
    """
    print(f"\n{Colors.BOLD}{Colors.HEADER}{'═' * 80}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}🔍 VISUALITZADOR D'INCIDÈNCIES XML{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}{'═' * 80}{Colors.END}")