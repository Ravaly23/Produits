# import xml.etree.cElementTree as ET
import lxml.etree as ET
import uuid
from pathlib import Path
from CTkMessagebox import CTkMessagebox as dialog
class Fournisseur:
    def __init__(self,nom,contact,reseauSociau):
        self.nom = nom
        self.contact = contact
        self.reseauSociau = reseauSociau
        
    def save(self):    
        fichier = Path("data/fournisseur.xml")
        
        if not fichier.exists():
            root = ET.Element("fournisseurs")
            fournisseur = ET.SubElement(root,"fournisseur",attrib={"id":str(uuid.uuid4())})
            ET.SubElement(fournisseur,"Nom").text = self.nom
            ET.SubElement(fournisseur,"contact").text = self.contact
            ET.SubElement(fournisseur,"Reseau_sociau").text = self.reseauSociau
            ET.indent(root,space="  ",level=0)
            tree = ET.ElementTree(root)
            save = tree.write("data/fournisseur.xml",encoding="utf-8",xml_declaration=True)
            msg = dialog(
                width=400,height=200,title='Information',message="Enregistré avec succès",
                icon="info",option_1="Okay",justify="center"
            )

        else :
            tree = ET.parse(fichier)
            root = tree.getroot()
            if len(self.getData(root)) == 0:
                 fournisseur = ET.SubElement(root,"fournisseur",attrib={"id":str(uuid.uuid4())})
                 ET.SubElement(fournisseur,"Nom").text = self.nom
                 ET.SubElement(fournisseur,"contact").text = self.contact
                 ET.SubElement(fournisseur,"Reseau_sociau").text = self.reseauSociau
                 ET.indent(root,space="  ",level=0)
                 save = tree.write("data/fournisseur.xml",encoding="utf-8",xml_declaration=True)
                 msg = dialog(
                     width=400,height=200,title='Information',message="Enregistré avec succès",
                     icon="info",option_1="Okay",justify="center"
                 )
            
    def getData(self,root):
            conditon = f".//fournisseur[Nom='{self.nom}' and contact='{self.contact}' and Reseau_sociau='{self.reseauSociau}']"
            fournisseur = root.xpath(conditon)
            return fournisseur

            
            
    @staticmethod    
    def getFournisseur():
        fichier  = Path("data/fournisseur.xml")
        if fichier.exists():            
            tree = ET.parse(fichier)
            root = tree.getroot()
            req = f".//fournisseur"
            info = root.findall(req)
            fournisseur = []
            for information in info:
                txt = f"{information.find('Nom').text}"
                fournisseur.append(txt)
            
            return fournisseur    
    
    @staticmethod
    def getDataUpdate(choix):
        nom = choix
        fichier  = Path("data/fournisseur.xml")
        tree = ET.parse(fichier)
        root = tree.getroot()
        req = f".//fournisseur[Nom='{nom}']"
        dataU = root.xpath(req)[0]
        info = [f"{dataU.find('Nom').text}",f"{dataU.find('contact').text}",f"{dataU.find('Reseau_sociau').text}",f"{dataU.get('id')}"]
        return info
    
    @staticmethod
    def modifFournisseur(choix,nouveauNom,nouveauContact,nouveauReseau):
        nom = choix
        fichier  = Path("data/fournisseur.xml")
        tree = ET.parse(fichier)
        root = tree.getroot()
        req = f".//fournisseur[Nom='{nom}']"
        dataModif = root.xpath(req)[0]
        if len(dataModif)!=0:
            dataModif.find("Nom").text = f"{nouveauNom}"
            dataModif.find("contact").text = f"{nouveauContact}"
            dataModif.find("Reseau_sociau").text = f"{nouveauReseau}"
            tree.write("data/fournisseur.xml",encoding="utf-8",xml_declaration=True)
            msg = dialog(
                    width=350,height=200,title="Modification",message="Modification reussie!",icon="info",
                    option_1="Okay"
            )    
            
    @staticmethod
    def getIdFournisseur(choix):
        nom = choix        
        fichier  = Path("data/fournisseur.xml")
        tree = ET.parse(fichier)
        root = tree.getroot()
        req = f".//fournisseur[Nom='{nom}']"
        idRecup = root.xpath(req)[0]     
        return idRecup.get('id')
    
   

                     
      
         