import lxml.etree as ET
from pathlib import Path
from src.model.Fournisseur import Fournisseur
from datetime import datetime
# from Fournisseur import Fournisseur
from CTkMessagebox import CTkMessagebox as dialog
from uuid import uuid4

class Produit:
    def __init__(self,nom,categorie,qte,prix,fournisseur):
        self.nom = nom
        self.categorie = categorie
        self.qte = qte
        self.prix = prix
        self.fournisseur = fournisseur
        
    def save(self):
        fichier = Path("data/produit.xml")
        dateAjout = self.dateAjout()
        
        if not fichier.exists():
            root = ET.Element("produits")
            idRecupFour = Fournisseur.getDataUpdate(self.fournisseur)
            attribut ={
                "id" : str(uuid4()),
                "idFournisseur" : idRecupFour[3]
            }          
            produit = ET.SubElement(root,"produit",attrib=attribut)
            ET.SubElement(produit,"nom").text = self.nom
            ET.SubElement(produit,"categorie").text = self.categorie
            ET.SubElement(produit,"quantite").text = self.qte
            ET.SubElement(produit,"prix").text = self.prix
            ET.SubElement(produit,"date_ajout").text = f"{dateAjout}"
            ET.indent(root,space="  ",level=0)
            tree = ET.ElementTree(root)
            tree.write("data/produit.xml",encoding="utf-8",xml_declaration = True)
            
        else:
            tree = ET.parse(fichier)
            root = tree.getroot()
            idRecupFour = Fournisseur.getDataUpdate(self.fournisseur)
            attribut ={
                "id" : str(uuid4()),
                "idFournisseur" : idRecupFour[3]
            } 
            
            x = "2025-12-18 13:48:28"
            produit = ET.SubElement(root,"produit",attrib=attribut)
            ET.SubElement(produit,"nom").text = self.nom
            ET.SubElement(produit,"categorie").text = self.categorie
            ET.SubElement(produit,"quantite").text = self.qte
            ET.SubElement(produit,"prix").text = self.prix
            ET.SubElement(produit,"date_ajout").text = f"{dateAjout}"
            ET.indent(root,space="  ",level=0)
            tree.write("data/produit.xml",encoding="utf-8",xml_declaration = True)
            
    @staticmethod
    def getAllProduct():
        fichier = Path("data/produit.xml")
        if fichier.exists():
            tree  = ET.parse(fichier)
            root = tree.getroot()
            rootfournisseur = ET.parse(Path("data/fournisseur.xml")).getroot()
            req = f".//produit"
            produit = root.findall(req)
            produits = []
            for p in produit:
                idFournisseur = p.get('idFournisseur')       
                recupNom = rootfournisseur.find(f".//fournisseur[@id='{idFournisseur}']")
                if len(recupNom) != 0 :
                    infoProduit = [
                        f"{p.find('nom').text}",
                        f"{p.find('categorie').text}",
                        f"{p.find('quantite').text}",
                        f"{p.find('prix').text}",
                        f"{recupNom.find('Nom').text}"
                    ]
                    produits.append(infoProduit)          
            return  produits  
        
    def tailleDonne(self):
        fichier  = Path("data/produit.xml")
        tree = ET.parse(fichier)
        root = tree.getroot()
        req = f".//produit"
        info = root.findall(req)
        return len(info)
    
    @staticmethod
    def supprimerProduit(info):
        idFournisseur = Fournisseur.getIdFournisseur(info[4])  
        fichier = Path("data/produit.xml")
        tree = ET.parse(fichier)
        root = tree.getroot()
        req = f".//produit[nom='{info[0]}' and categorie='{info[1]}' and @idFournisseur='{idFournisseur}' and quantite='{info[2]}' and prix='{info[3]}']"
        element = root.xpath(req)[0]
        if len(element)!=0:
            msg = dialog(
                width=350,height=200,title="Confirmation de suppression",message=f"Voulez-vous supprimer {element.find('nom').text} de vos produits?",
                justify='center',option_1="Confirmer",option_2="Annuler"
            )
            if msg.get() == "Confirmer":
                root.remove(element)
                tree.write("data/produit.xml",encoding="utf-8",xml_declaration=True)
                
    @staticmethod
    def modifProduit(info,nouveauInfo): 
        idFournisseur = Fournisseur.getIdFournisseur(info['FOURNISSEUR'])  
        fichier = Path("data/produit.xml")
        tree = ET.parse(fichier)
        root = tree.getroot()
        nom = info['NOM']
        categorie = info['CATEGORIE']
        quantite = info['QUANTITE']
        prix = info['PRIX']
        req = f".//produit[nom='{nom}'  and categorie='{categorie}' and @idFournisseur='{idFournisseur}' and quantite='{quantite}' and prix='{prix}']"
        element = root.xpath(req)[0]
        # print(element)
        # element
        element.find("nom").text = f"{nouveauInfo[0]}"
        element.find("categorie").text = f"{nouveauInfo[1]}"
        element.find("quantite").text = f"{nouveauInfo[2]}"
        element.find("prix").text = f"{nouveauInfo[3]}"
        element.set('idFournisseur',f"{Fournisseur.getIdFournisseur(nouveauInfo[4])}")
        
        tree.write("data/produit.xml",encoding="utf-8",xml_declaration=True)  
        
        
    def dateAjout(self):    
            return datetime.today().strftime("%Y-%m-%d %T")
        
            
           
