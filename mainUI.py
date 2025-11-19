"""
main_mostrar.py
Programa principal per visualitzar incidències XML amb percentatges
TA04 - Llenguatge de Marques
"""
import sys
from src.Functions.show_xml import *

def main():
    """
    Funció principal del visualitzador
    """
    fitxer_xml = "src/files/incidencies.xml"

    # Mostrar capçaleraa
    mostrar_capçalera()

    # Llegir XML
    root = llegir_xml(fitxer_xml)
    if not root:
        return

    # Bucle principal del menú
    while True:
        mostrar_menu()
        opcio = input(f"\n{Colors.BOLD}Tria una opció: {Colors.END}").strip()

        if opcio == '1':
            # Opció 1: Mostrar totes les incidències
            mostrar_resum(root)
            input(f"\n{Colors.CYAN}Prem ENTER per veure totes les incidències...{Colors.END}")
            mostrar_totes_incidencies(root)

        elif opcio == '2':
            # Opció 2: Només mostrar resum
            mostrar_resum(root)

        elif opcio == '3':
            # Opció 3: Filtrar per prioritat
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
            # Opció 4: Filtrar per tipus d'equip
            try:
                tipus_equips, hi_ha_altres, altres_count = mostrar_menu_tipus_equip(root)

                if tipus_equips is None:
                    continue

                sub_opcio = input(f"\n{Colors.BOLD}Tria tipus d'equip: {Colors.END}").strip()

                try:
                    index = int(sub_opcio) - 1

                    # Si escull "Altres"
                    if hi_ha_altres and index == len(tipus_equips):
                        mostrar_altres_tipus_equip(root)
                    # Si escull un tipus vàlid
                    elif 0 <= index < len(tipus_equips):
                        mostrar_per_tipus_equip(root, tipus_equips[index])
                    else:
                        print(f"{Colors.RED}❌ Opció no vàlida{Colors.END}")

                except ValueError:
                    print(f"{Colors.RED}❌ Has d'introduir un número{Colors.END}")
            except Exception as e:
                print(f"{Colors.RED}❌ Error: {str(e)}{Colors.END}")

        elif opcio == '0':
            # Opció 0: Sortir
            print(f"\n{Colors.GREEN}👋 Fins aviat!{Colors.END}\n")
            break

        else:
            print(f"\n{Colors.RED}❌ Opció no vàlida{Colors.END}")

# Capturar tots els errors i mostrar missatge personalitzat
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}👋 Programa interromput per l'usuari{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}❌ Error inesperat: {str(e)}{Colors.END}")
        sys.exit(1)