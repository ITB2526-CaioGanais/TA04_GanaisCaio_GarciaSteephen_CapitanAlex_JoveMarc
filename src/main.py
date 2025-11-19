"""
main_completo.py
Programa principal integrat amb totes les funcionalitats
TA04 - Llenguatge de Marques
"""

import sys
from functions.functions import *
from functions.show_xml import *
from functions.json_functions import *


def mostrar_menu_principal():
    """
    Mostra el menú principal del programa
    """
    print(f"\n{Colors.BOLD}{Colors.HEADER}{'═' * 80}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}🎯 GESTOR D'INCIDÈNCIES - MENÚ PRINCIPAL{Colors.END}")
    print(f"{Colors.BOLD}{Colors.HEADER}{'═' * 80}{Colors.END}")

    print(f"\n{Colors.BOLD}Conversió de formats:{Colors.END}")
    print(f"  {Colors.GREEN}[1]{Colors.END} CSV → XML (Convertir incidències)")
    print(f"  {Colors.GREEN}[2]{Colors.END} XML → JSON (Exportar a JSON)")

    print(f"\n{Colors.BOLD}Visualització:{Colors.END}")
    print(f"  {Colors.CYAN}[3]{Colors.END} Visualitzar incidències XML")

    print(f"\n{Colors.BOLD}Flux complet:{Colors.END}")
    print(f"  {Colors.YELLOW}[4]{Colors.END} Fer tot el procés (CSV→XML→JSON)")

    print(f"\n  {Colors.RED}[0]{Colors.END} Sortir")
    print(f"\n{Colors.BOLD}{Colors.HEADER}{'═' * 80}{Colors.END}")


def proces_csv_a_xml():
    """
    Executa el procés de conversió CSV a XML
    """
    fitxer_entrada = "files/incidencies.csv"
    fitxer_sortida = "files/incidencies.xml"

    print("\n" + "=" * 60)
    print("🔄 CONVERSOR CSV → XML")
    print("=" * 60 + "\n")

    incidencies = llegir_csv(fitxer_entrada)
    if not incidencies:
        return False

    print()
    arbre_xml = convertir_a_xml(incidencies)
    print()

    if not guardar_xml(arbre_xml, fitxer_sortida):
        return False

    print("\n" + "=" * 60)
    print("🔍 VALIDANT XML GENERAT...")
    print("=" * 60)

    validar_xml(fitxer_sortida)
    mostrar_consells()

    print("\n" + "=" * 60)
    print("✨ Conversió CSV→XML completada!")
    print("=" * 60)

    return True


def proces_xml_a_json():
    """
    Executa el procés d'exportació XML a JSON
    """
    fitxer_xml = "files/incidencies.xml"
    fitxer_json = "files/incidencies.json"

    return processar_i_guardar_json(fitxer_xml, fitxer_json)


def visualitzar_xml():
    """
    Executa el visualitzador d'incidències XML
    """
    fitxer_xml = "files/incidencies.xml"

    mostrar_capçalera()
    root = llegir_xml(fitxer_xml)

    if not root:
        return

    while True:
        mostrar_menu()
        opcio = input(f"\n{Colors.BOLD}Tria una opció: {Colors.END}").strip()

        if opcio == '1':
            mostrar_resum(root)
            input(f"\n{Colors.CYAN}Prem ENTER per veure totes les incidències...{Colors.END}")
            mostrar_totes_incidencies(root)

        elif opcio == '2':
            mostrar_resum(root)

        elif opcio == '3':
            mostrar_menu_prioritat()
            sub_opcio = input(f"\n{Colors.BOLD}Tria prioritat: {Colors.END}").strip()

            if sub_opcio == '1':
                mostrar_per_prioritat(root, 'alta')
            elif sub_opcio == '2':
                mostrar_per_prioritat(root, 'mitjana')
            elif sub_opcio == '3':
                mostrar_per_prioritat(root, 'baixa')
            else:
                print(f"{Colors.RED}❌ Opció no vàlida{Colors.END}")

        elif opcio == '4':
            try:
                tipus_equips, hi_ha_altres, altres_count = mostrar_menu_tipus_equip(root)

                if tipus_equips is None:
                    continue

                sub_opcio = input(f"\n{Colors.BOLD}Tria tipus d'equip: {Colors.END}").strip()

                try:
                    index = int(sub_opcio) - 1

                    if hi_ha_altres and index == len(tipus_equips):
                        mostrar_altres_tipus_equip(root)
                    elif 0 <= index < len(tipus_equips):
                        mostrar_per_tipus_equip(root, tipus_equips[index])
                    else:
                        print(f"{Colors.RED}❌ Opció no vàlida{Colors.END}")

                except ValueError:
                    print(f"{Colors.RED}❌ Has d'introduir un número{Colors.END}")
            except Exception as e:
                print(f"{Colors.RED}❌ Error: {str(e)}{Colors.END}")

        elif opcio == '0':
            break
        else:
            print(f"\n{Colors.RED}❌ Opció no vàlida{Colors.END}")


def flux_complet():
    """
    Executa tot el flux: CSV→XML→JSON
    """
    print(f"\n{Colors.BOLD}{Colors.YELLOW}🚀 EXECUTANT FLUX COMPLET{Colors.END}")
    print(f"{Colors.BOLD}{Colors.YELLOW}{'═' * 80}{Colors.END}\n")

    # Pas 1: CSV → XML
    print(f"{Colors.BOLD}📍 Pas 1/2: Conversió CSV → XML{Colors.END}")
    if not proces_csv_a_xml():
        print(f"{Colors.RED}❌ Error en la conversió CSV→XML{Colors.END}")
        return False

    input(f"\n{Colors.CYAN}Prem ENTER per continuar amb l'exportació a JSON...{Colors.END}")

    # Pas 2: XML → JSON
    print(f"\n{Colors.BOLD}📍 Pas 2/2: Exportació XML → JSON{Colors.END}")
    if not proces_xml_a_json():
        print(f"{Colors.RED}❌ Error en l'exportació XML→JSON{Colors.END}")
        return False

    print(f"\n{Colors.BOLD}{Colors.GREEN}{'═' * 80}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.GREEN}✨ FLUX COMPLET FINALITZAT AMB ÈXIT!{Colors.END}")
    print(f"{Colors.BOLD}{Colors.GREEN}{'═' * 80}{Colors.END}\n")

    return True


def main():
    """
    Funció principal amb menú integrat
    """
    try:
        while True:
            mostrar_menu_principal()
            opcio = input(f"\n{Colors.BOLD}Tria una opció: {Colors.END}").strip()

            if opcio == '1':
                proces_csv_a_xml()
                input(f"\n{Colors.CYAN}Prem ENTER per tornar al menú...{Colors.END}")

            elif opcio == '2':
                proces_xml_a_json()
                input(f"\n{Colors.CYAN}Prem ENTER per tornar al menú...{Colors.END}")

            elif opcio == '3':
                visualitzar_xml()
                print(f"\n{Colors.GREEN}👋 Tornant al menú principal...{Colors.END}")

            elif opcio == '4':
                flux_complet()
                input(f"\n{Colors.CYAN}Prem ENTER per tornar al menú...{Colors.END}")

            elif opcio == '0':
                print(f"\n{Colors.GREEN}👋 Fins aviat!{Colors.END}\n")
                break

            else:
                print(f"\n{Colors.RED}❌ Opció no vàlida{Colors.END}")

    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}👋 Programa interromput per l'usuari{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}❌ Error inesperat: {str(e)}{Colors.END}")
        sys.exit(1)


if __name__ == "__main__":
    main()