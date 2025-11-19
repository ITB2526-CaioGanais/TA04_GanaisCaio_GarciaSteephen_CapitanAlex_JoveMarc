"""
funcions_mostrar.py
Funcions per visualitzar incidències XML amb filtres de validació
TA04 - Llenguatge de Marques
"""
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta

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

def validar_data(data_str):
    """
    Valida que la data sigui coherent (dins dels últims 2 anys)
    Args:
        data_str: String amb la data en format dd/mm/yyyy o altres formats
    Returns:
        bool: True si la data és vàlida, False altrament
    """
    if not data_str or data_str.strip() == '':
        return False

    try:
        # Intentar diversos formats de data
        formats = ['%d/%m/%Y', '%Y-%m-%d', '%d-%m-%Y', '%Y/%m/%d']
        data = None

        for fmt in formats:
            try:
                data = datetime.strptime(data_str.strip(), fmt)
                break
            except ValueError:
                continue

        if data is None:
            return False

        # Obtenir data actual
        avui = datetime.now()

        # Data mínima: 2 anys enrere
        data_minima = avui - timedelta(days=730)  # 2 anys

        # Data màxima: avui (no pot ser futura)
        data_maxima = avui

        # Validar que estigui dins del rang
        return data_minima <= data <= data_maxima

    except Exception:
        return False

def validar_tipus_equip(tipus):
    """
    Valida que el tipus d'equip sigui coherent
    - Màxim 25 caràcters
    - Mínim 3 caràcters per evitar entrades massa curtes
    Args:
        tipus: String amb el tipus d'equip
    Returns:
        bool: True si el tipus és vàlid, False altrament
    """
    if not tipus or tipus.strip() == '':
        return False

    tipus_net = tipus.strip()

    # Validar longitud
    if len(tipus_net) > 25 or len(tipus_net) < 3:
        return False

    # Validar que no sigui només números o caràcters especials
    if not any(c.isalpha() for c in tipus_net):
        return False

    return True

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

def incidencia_es_valida(incidencia):
    """
    Verifica si una incidència és vàlida segons els criteris de filtrat
    Args:
        incidenciaa: Element XML amb la incidència
    Returns:
        bool: True si és vàlida, False altrament
    """
    # Validar data
    data = incidencia.find('data_deteccio').text
    if not validar_data(data):
        return False

    # Validar tipus d'equip
    tipus_equip = incidencia.find('tipus_equip').text
    if not validar_tipus_equip(tipus_equip):
        return False

    return True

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
    Compta les incidències per prioritat (només les vàlides)
    Args:
        root: Element arrel del XML
    Returns:
        dict: Diccionari amb el recompte per prioritat
    """
    incidencies = root.findall('incidencia')
    prioritats = {'alta': 0, 'mitjana': 0, 'baixa': 0, 'altres': 0}

    for inc in incidencies:
        # Només comptar si la incidència és vàlida
        if not incidencia_es_valida(inc):
            continue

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

def mostrar_barra_percentatge(percentatge, amplada=30):
    """
    Mostra una barra de progrés visual per al percentatge
    Args:
        percentatge: Percentatge a mostrar (0-100)
        amplada: Amplada de la barra en caràcters
    Returns:
        str: Barra visual amb el percentatge
    """
    ple = int((percentatge / 100) * amplada)
    buit = amplada - ple

    # Seleccionar color segons el percentatge
    if percentatge >= 50:
        color = Colors.RED
    elif percentatge >= 20:
        color = Colors.YELLOW
    else:
        color = Colors.GREEN

    barra = f"{color}{'█' * ple}{Colors.END}{'░' * buit}"
    return f"[{barra}] {percentatge:.1f}%"

def mostrar_resum(root):
    """
    Mostra un resum general de totes les incidències vàlides amb percentatges
    Args:
        root: Element arrel del XML
    """
    incidencies = root.findall('incidencia')
    total_original = len(incidencies)

    # Comptar només les vàlides
    incidencies_valides = [inc for inc in incidencies if incidencia_es_valida(inc)]
    total = len(incidencies_valides)

    prioritats = comptar_prioritats(root)

    # Calcular percentatges
    if total_original > 0:
        percentatge_valides = (total / total_original) * 100
        percentatge_filtrades = ((total_original - total) / total_original) * 100
    else:
        percentatge_valides = 0
        percentatge_filtrades = 0

    # Mostrar resum
    print(f"\n{Colors.BOLD}{Colors.HEADER}{'═' * 80}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}📊 RESUM GENERAL D'INCIDÈNCIES{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}{'═' * 80}{Colors.END}\n")

    print(f"{Colors.BOLD}Total d'incidències al fitxer:{Colors.END} {Colors.CYAN}{total_original}{Colors.END}")
    print(f"{Colors.BOLD}Incidències vàlides (mostrades):{Colors.END} {Colors.GREEN}{total}{Colors.END} {mostrar_barra_percentatge(percentatge_valides)}")

    if total_original != total:
        filtrades = total_original - total
        print(f"{Colors.BOLD}Incidències filtrades:{Colors.END} {Colors.YELLOW}{filtrades}{Colors.END} {mostrar_barra_percentatge(percentatge_filtrades)}")
        print(f"{Colors.YELLOW}   (dates invàlides o tipus d'equip incorrecte){Colors.END}")

    # Calcular percentatges per prioritat
    print(f"\n{Colors.BOLD}Per prioritat:{Colors.END}")

    if total > 0:
        perc_alta = (prioritats['alta'] / total) * 100
        perc_mitjana = (prioritats['mitjana'] / total) * 100
        perc_baixa = (prioritats['baixa'] / total) * 100
        perc_altres = (prioritats['altres'] / total) * 100

        print(f"   {Colors.RED}🔴 Alta:{Colors.END} {prioritats['alta']:3d} {mostrar_barra_percentatge(perc_alta)}")
        print(f"   {Colors.YELLOW}🟡 Mitjana:{Colors.END} {prioritats['mitjana']:3d} {mostrar_barra_percentatge(perc_mitjana)}")
        print(f"   {Colors.GREEN}🟢 Baixa:{Colors.END} {prioritats['baixa']:3d} {mostrar_barra_percentatge(perc_baixa)}")
        if prioritats['altres'] > 0:
            print(f"   ⚪ Altres: {prioritats['altres']:3d} {mostrar_barra_percentatge(perc_altres)}")
    else:
        print(f"   {Colors.RED}No hi ha incidències vàlides per mostrar{Colors.END}")

def mostrar_totes_incidencies(root):
    """
    Mostra totes les incidències vàlides una per una
    Args:
        root: Element arrel del XML
    """
    mostrades = 0
    for incidencia in root.findall('incidencia'):
        if incidencia_es_valida(incidencia):
            mostrar_incidencia(incidencia)
            mostrades += 1

    print(f"\n{Colors.GREEN}✅ S'han mostrat {mostrades} incidències vàlides!{Colors.END}")

def mostrar_per_prioritat(root, prioritat_filtre):
    """
    Mostra només les incidències vàlides d'una prioritat específica amb percentatge
    Args:
        root: Element arrel del XML
        prioritat_filtre: 'alta', 'mitjana' o 'baixa'
    """
    incidencies = root.findall('incidencia')
    trobades = 0

    # Comptar total vàlides per calcular percentatge
    total_valides = sum(1 for inc in incidencies if incidencia_es_valida(inc))

    for inc in incidencies:
        # Només mostrar si és vàlida
        if not incidencia_es_valida(inc):
            continue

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

    # Calcular percentatge
    percentatge = (trobades / total_valides * 100) if total_valides > 0 else 0

    if trobades == 0:
        print(f"\n{Colors.YELLOW}⚠️  No s'han trobat incidències vàlides amb prioritat {prioritat_filtre}{Colors.END}")
    else:
        print(f"\n{Colors.GREEN}✅ S'han mostrat {trobades} incidències amb prioritat {prioritat_filtre}!{Colors.END}")
        print(f"   {mostrar_barra_percentatge(percentatge, 30)}")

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
        'monitor / pantalla': 'Monitor',
        'monitor/pantalla': 'Monitor',
        'monitor': 'Monitor',
        'pantalla': 'Monitor',
        'screen': 'Monitor',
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
    Obté tots els tipus d'equips únics de les incidències vàlides amb percentatges
    Filtra només els tipus vàlids
    Args:
        root: Element arrel del XML
    Returns:
        tuple: (llista de tuplas (tipus, count, percentatge), si hi ha altres, total)
    """
    # Tipus d'equips vàlids (màxim 10 caràcters cada un)
    tipus_valids = [
        'Ordinador',
        'Portàtil',
        'Impressora',
        'Servidor',
        'Monitor',
        'Projector',
        'Equip de so'
    ]

    incidencies = root.findall('incidencia')
    tipus_count = {}
    altres_count = 0
    total_valides = 0

    for inc in incidencies:
        # Només processar incidències vàlides
        if not incidencia_es_valida(inc):
            continue

        total_valides += 1
        tipus = inc.find('tipus_equip').text
        if tipus and tipus.strip():
            # Intentar normalitzar
            tipus_normalitzat = normalitzar_tipus_equip(tipus)
            if tipus_normalitzat:
                tipus_count[tipus_normalitzat] = tipus_count.get(tipus_normalitzat, 0) + 1
            else:
                altres_count += 1

    # Crear llista amb percentatges
    tipus_amb_percentatge = []
    for tipus in tipus_valids:
        if tipus in tipus_count:
            count = tipus_count[tipus]
            percentatge = (count / total_valides * 100) if total_valides > 0 else 0
            tipus_amb_percentatge.append((tipus, count, percentatge))

    hi_ha_altres = altres_count > 0
    altres_percentatge = (altres_count / total_valides * 100) if total_valides > 0 else 0

    return tipus_amb_percentatge, hi_ha_altres, altres_count, altres_percentatge, total_valides

def mostrar_menu_tipus_equip(root):
    """
    Mostra el menú de selecció de tipus d'equip amb percentatges
    Args:
        root: Element arrel del XML
    Returns:
        tuple: (llista de tipus, si hi ha altres, altres_count) sempre 3 valors
    """
    try:
        tipus_equips, hi_ha_altres, altres_count, altres_perc, total = obtenir_tipus_equips(root)

        if not tipus_equips and not hi_ha_altres:
            print(f"{Colors.RED}❌ No s'han trobat tipus d'equips vàlids{Colors.END}")
            return None, False, 0

        print(f"\n{Colors.BOLD}Filtre per tipus d'equip:{Colors.END}")
        print(f"{Colors.BOLD}{'─' * 60}{Colors.END}")

        for i, (tipus, count, perc) in enumerate(tipus_equips, 1):
            print(f"  {Colors.CYAN}[{i}]{Colors.END} {tipus:15s} {count:3d} incidències  {mostrar_barra_percentatge(perc, 20)}")

        if hi_ha_altres:
            print(f"  {Colors.YELLOW}[{len(tipus_equips) + 1}]{Colors.END} {'Altres':15s} {altres_count:3d} incidències  {mostrar_barra_percentatge(altres_perc, 20)}")

        print(f"{Colors.BOLD}{'─' * 60}{Colors.END}")
        print(f"{Colors.BOLD}Total d'incidències vàlides: {total}{Colors.END}")

        # Retornar només els noms dels tipus per compatibilitat
        tipus_noms = [tipus for tipus, _, _ in tipus_equips]
        return tipus_noms, hi_ha_altres, altres_count
    except Exception as e:
        print(f"{Colors.RED}❌ Error mostrant menú: {str(e)}{Colors.END}")
        return None, False, 0

def mostrar_per_tipus_equip(root, tipus_equip_filtre):
    """
    Mostra només les incidències vàlides d'un tipus d'equip específic amb percentatge
    Args:
        root: Element arrel del XML
        tipus_equip_filtre: Tipus d'equip a filtrar
    """
    incidencies = root.findall('incidencia')
    trobades = 0

    # Comptar total vàlides per calcular percentatge
    total_valides = sum(1 for inc in incidencies if incidencia_es_valida(inc))

    for inc in incidencies:
        # Només mostrar si és vàlida
        if not incidencia_es_valida(inc):
            continue

        tipus = inc.find('tipus_equip').text or ''
        tipus = tipus.strip()

        # Normalitzar el tipus per comparar
        tipus_normalitzat = normalitzar_tipus_equip(tipus)

        if tipus_normalitzat == tipus_equip_filtre:
            mostrar_incidencia(inc)
            trobades += 1

    # Calcular percentatge
    percentatge = (trobades / total_valides * 100) if total_valides > 0 else 0

    if trobades == 0:
        print(f"\n{Colors.YELLOW}⚠️  No s'han trobat incidències vàlides amb el tipus d'equip '{tipus_equip_filtre}'{Colors.END}")
    else:
        print(f"\n{Colors.GREEN}✅ S'han mostrat {trobades} incidències amb tipus d'equip '{tipus_equip_filtre}'!{Colors.END}")
        print(f"   {mostrar_barra_percentatge(percentatge, 30)}")

def mostrar_altres_tipus_equip(root):
    """
    Mostra les incidències vàlides amb tipus d'equip que no són estàndard amb percentatge
    Args:
        root: Element arrel del XML
    """
    incidencies = root.findall('incidencia')
    trobades = 0

    # Comptar total vàlides per calcular percentatge
    total_valides = sum(1 for inc in incidencies if incidencia_es_valida(inc))

    for inc in incidencies:
        # Només mostrar si és vàlida
        if not incidencia_es_valida(inc):
            continue

        tipus = inc.find('tipus_equip').text or ''
        tipus = tipus.strip()

        # Si no es pot normalitzar, és "altres"
        tipus_normalitzat = normalitzar_tipus_equip(tipus)

        if tipus and not tipus_normalitzat:
            mostrar_incidencia(inc)
            trobades += 1

    # Calcular percentatge
    percentatge = (trobades / total_valides * 100) if total_valides > 0 else 0

    if trobades == 0:
        print(f"\n{Colors.YELLOW}⚠️  No s'han trobat incidències vàlides amb altres tipus d'equips{Colors.END}")
    else:
        print(f"\n{Colors.GREEN}✅ S'han mostrat {trobades} incidències amb altres tipus d'equips!{Colors.END}")
        print(f"   {mostrar_barra_percentatge(percentatge, 30)}")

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