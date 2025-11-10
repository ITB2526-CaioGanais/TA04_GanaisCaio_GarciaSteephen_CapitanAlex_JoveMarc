from src.Functions.Functions import *


def main():
    """
    Funció principal que coordina tot el procés de conversió
    """
    # Noms dels fitxers
    fitxer_entrada = "src/files/incidencies.csv"
    fitxer_sortida = "src/files/incidencies.xml"
    
    # Capçalera
    print("="*60)
    print("🔄 CONVERSOR CSV → XML")
    print("="*60)
    print()
    
    # Pas 1: Llegir CSV
    incidencies = llegir_csv(fitxer_entrada)
    if not incidencies:
        return
    
    print()
    
    # Pas 2: Convertir a XML
    arbre_xml = convertir_a_xml(incidencies)
    
    print()
    
    # Pas 3: Guardar XML
    if not guardar_xml(arbre_xml, fitxer_sortida):
        return
    
    print()
    print("="*60)
    print("🔍 VALIDANT XML GENERAT...")
    print("="*60)
    
    # Pas 4: Validar XML
    validar_xml(fitxer_sortida)
    
    # Pas 5: Mostrar consells
    mostrar_consells()
    
    print("\n" + "="*60)
    print("✨ Procés completat amb èxit!")
    print("="*60)


if __name__ == "__main__":
    main()
