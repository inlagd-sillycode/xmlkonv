import xml.etree.ElementTree as ET

def build_xml(lines):
    root = ET.Element("People")

    current_person = None
    current_entity = None  # Pekar på person eller child-node (familymember)

    for line in lines:
        parts = line.strip().split("|")
        prefix = parts[0]

        if prefix == "P":
            # Ny person
            current_person = ET.SubElement(root, "Person")
            ET.SubElement(current_person, "FirstName").text = parts[1]
            ET.SubElement(current_person, "LastName").text = parts[2]

            current_entity = current_person

        elif prefix == "F":
            # Ny familjemedlem till nuvarande person
            familymember = ET.SubElement(current_person, "FamilyMember")
            ET.SubElement(familymember, "Name").text = parts[1]
            ET.SubElement(familymember, "BirthYear").text = parts[2] if len(parts) > 2 else None

            current_entity = familymember  # Nu är vi på child-noden familymember

        elif prefix == "T":
            phone = ET.SubElement(current_entity, "Phone")
            ET.SubElement(phone, "Mobile").text = parts[1]
            ET.SubElement(phone, "Landline").text = parts[2] if len(parts) > 2 else None

        elif prefix == "A":
            # Lägg till adress till aktuell nod person eller familymember
            address = ET.SubElement(current_entity, "Address")
            ET.SubElement(address, "Street").text = parts[1]
            ET.SubElement(address, "City").text = parts[2]
            ET.SubElement(address, "Zip").text = parts[3]

    return ET.ElementTree(root)

def main():

    # Läs inputfilen
    with open("input.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Bygg XML
    xml_tree = build_xml(lines)

    # Skriv till fil
    xml_tree.write("output.xml", encoding="utf-8", xml_declaration=True)

    print(f"XML skrevs till: output.xml")


if __name__ == "__main__":
    main()
