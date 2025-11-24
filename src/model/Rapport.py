import lxml.etree as ET
from pathlib import Path
from datetime import datetime
import json
from reportlab.platypus import SimpleDocTemplate,Table,TableStyle,Paragraph,Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch


class Rapport:
    def __init__(self,fichier='data/produit.xml'):
        self.fichier = Path(fichier)
        self.rapport = {}
        self.dateMaintenant = datetime(year=datetime.today().year,month=datetime.today().month,day=datetime.today().day,hour=datetime.today().hour,minute=datetime.today().minute,second=datetime.today().second)
        
    def rapportTrimestriel(self):
        if self.fichier.exists():
            self.rapport = {}
            tree = ET.parse(self.fichier)
            root = tree.getroot()
            produits = root.findall(".//produit")
            for pro in produits:
                date_ajoutStr = pro.find('date_ajout').text
                date_ajout = self.strToDate(date_ajoutStr)
                categorie = pro.find('categorie').text
                quantite = int(pro.find('quantite').text)
                prix_unitaire = float(pro.find('prix').text)
                valeur_produits = quantite * prix_unitaire

                if date_ajout.month in [(self.dateMaintenant.month -2),(self.dateMaintenant.month -1),(self.dateMaintenant.month)]:
                    if categorie not in self.rapport:
                        self.rapport[categorie] = {
                            "total_quantite" : 0,
                            "valeur_stock" : 0.0,
                            "nombre_produit" :0
                        }
                        
                    self.rapport[categorie]['total_quantite'] += quantite
                    self.rapport[categorie]['valeur_stock'] += valeur_produits
                    self.rapport[categorie]['nombre_produit'] += 1

                        
            return self.rapport
        
    def rapportAnnuel(self):
        if self.fichier.exists():
            self.rapport = {}
            tree = ET.parse(self.fichier)
            root = tree.getroot()
            produits = root.findall(".//produit")
            for pro in produits:
                date_ajoutStr = pro.find('date_ajout').text
                # print(type(date_ajoutStr))
                date_ajout = self.strToDate(date_ajoutStr)
                categorie = pro.find('categorie').text
                quantite = int(pro.find('quantite').text)
                prix_unitaire = float(pro.find('prix').text)
                valeur_produits = quantite * prix_unitaire
                if date_ajout.month  <= (self.dateMaintenant.month) and date_ajout.month >= (self.dateMaintenant.month -12):
                    if categorie not in self.rapport:
                        self.rapport[categorie] = {
                            "total_quantite" : 0,
                            "valeur_stock" : 0.0,
                            "nombre_produit" :0
                        }
                        
                    self.rapport[categorie]['total_quantite'] += quantite
                    self.rapport[categorie]['valeur_stock'] += valeur_produits
                    self.rapport[categorie]['nombre_produit'] += 1
                        
            return self.rapport       
                    
                
                
    def strToDate(self,stringDate):
        return datetime.strptime(stringDate,"%Y-%m-%e %H:%M:%S")  
    
    def genererJson(self,choix,nomF):   
        if choix == 'Annuel':
            self.exporter_json(data_rapport=self.rapportAnnuel(),nom_fichier=nomF)
            
        elif choix == 'Trimestriel' :
            self.exporter_json(data_rapport=self.rapportTrimestriel(),nom_fichier=nomF)    
        
        
    def exporter_json(self,data_rapport,nom_fichier):
       with open(nom_fichier,'w',encoding="utf-8") as f:
          json.dump(data_rapport,f,indent=4,ensure_ascii=False)
          
    def genererPdf(self,choix,nomFichier):
        self.tableau_data = [
            ['Categorie','Nombres des produits','Quantite totale','Valeur Stock (Ar)'] #entete
        ]
        
        if choix == 'Annuel' :           
        #remplir la table
            for categorie,donne in self.rapportAnnuel().items():
               self.tableau_data.append([
                categorie,
                donne['nombre_produit'],
                donne['total_quantite'],
                donne['valeur_stock']
               ])
        
            self.exporter_pdf(dataAGenerer=self.tableau_data,nomF=nomFichier,type="Annuel")
            return True
        elif choix == 'Trimestriel':
            for categorie,donne in self.rapportTrimestriel().items():
               self.tableau_data.append([
                categorie,
                donne['nombre_produit'],
                donne['total_quantite'],
                donne['valeur_stock']
               ])
        
            self.exporter_pdf(dataAGenerer=self.tableau_data,nomF=nomFichier,type="Trimestriel")
            return True
      
    def exporter_pdf(self,dataAGenerer,nomF,type):
                
        #Creer le document  
        doc = SimpleDocTemplate(
            nomF,
            rightMargin = inch/2,
            leftMargin=inch/2,
            topMargin=inch/2,
            bottomMargin=inch/2
        )  
        styles = getSampleStyleSheet()
        story = []
        titre = Paragraph(f"Rapport d'inventaire {type}",styles['h1'])
        story.append(titre)
        story.append(Paragraph(f"Date du rapport :<b>{datetime.today().strftime("%d-%m-%Y %T")}</b>"))
        story.append(Spacer(1,0.25 * inch)) #ajouter un espace
        
        #Creer l'objet table
        table = Table(
            dataAGenerer,
            colWidths=[2*inch,1.8*inch,1.3*inch,1.5*inch]
        )  
        
        #definir le style du tableau
        styleTab = TableStyle(
            [
                #bordure
                ('GRID',(0,0),(-1,-1),1,colors.black),
                ('BOX',(0,0),(-1,-1),2,colors.black),
                
                #Entete ligne0
                ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#4CAF50')),
                ('TEXTCOLOR',(0,0),(-1,0),colors.whitesmoke),
                ('ALIGN',(0,0),(-1,0),'CENTER'),
                ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
                
                #Corps du tableau (ligne 1 a la fin)
                ('BACKGROUND',(0,1),(-1,-1),colors.HexColor('#F5F5F5')),
                ('ALIGN',(0,0),(-1,-1),'LEFT'),
        
                #Alignement des chiffres (qte et Valeur) a droite
                ('ALIGN',(1,1),(-1,-1),'CENTER')
            ]
        )
        
        #Appliquer le style et ajouter le tableau a l'histoire
        table.setStyle(styleTab)
        story.append(table)
        
        #Generer le pdf
        doc.build(story)

              
# rapport = Rapport()
# # print(type(rapport.rapportTrimestriel()))
# # rTrim = rapport.rapportAnnuel()
# rapport.genererPdf()
# rapport.genererJson('Annuel')
# for categorie,donnee in rTrim.items():
#     # info = f"{categorie} :Total quantite ->{rTrim[categorie]['total_quantite']} , valeur ->{rTrim[categorie]['valeur_stock']} ,nombre des produits ->{rTrim[categorie]['nombre_produit']}" 
#     # print(info)
#     info = f"categorie :{categorie} total_qte :{donnee['total_quantite']} valeur_stk :{donnee['valeur_stock']} nbre_pro :{donnee['nombre_produit']}"
#     print(info)
             
    
    
    


