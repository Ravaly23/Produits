from customtkinter import CTkToplevel as win ,CTkLabel as label ,CTkFrame as panel,CTkEntry as field,StringVar,CTkButton as btn,CTkImage as img,CTkComboBox as combobox
from CTkMessagebox import CTkMessagebox as dialog
from PIL import Image
from src.model.Fournisseur import Fournisseur
from pathlib import Path
import lxml.etree as ET
class AjoutFournisseur(win):
    def __init__(self, *args, fg_color = None, **kwargs):
        super().__init__(*args, fg_color=fg_color, **kwargs)
        self.formulaireAjout()
        self.title('Ajout des fournisseurs')
        self.resizable(False,False)
        
    def formulaireAjout(self):         
           self.nom = StringVar()
           self.contact = StringVar()
           self.reseauSociaux = StringVar()
           self.panel = panel(self,width=600,height=400,corner_radius=0.9)
           self.save = img(
                light_image=Image.open("icone/save.png"),
                dark_image=Image.open("icone/save.png"),
                size=(20,20)            
            )
           self.delete = img(
                light_image=Image.open("icone/delete.jpg"),
                dark_image=Image.open("icone/delete.jpg"),
                size=(20,20)
            )
           self.update = img(
                light_image=Image.open("icone/update.png"),
                dark_image=Image.open("icone/update.png"),
                size=(20,20)
            )
           self.combo = StringVar()
           self.choisir()
           self.listeFournisseur = combobox(self.panel,width=200,height=30,corner_radius=4,justify='center',values=self.choix,variable=self.combo,command=self.fonctionChoisir)
           self.enregistrer = btn(self.panel,width=200,height=30,corner_radius=4,text='enregistrer',command=self.enregistrerP,fg_color="#2ECC71",image=self.save)
           self.modifier= btn(self.panel,width=140,height=30,text="modifier",image=self.update,fg_color="#F39C12",command=self.modifFournisseur)
           self.supprimer = btn(self.panel,width=200,height=30,corner_radius=4,text='supprimer',command=self.suppressionFournisseur,fg_color="#C0392B",image=self.delete)
           self.labelP = label(self.panel,text='Ajout des fournisseurs',text_color='white')
           self.labelNom = label(self.panel,text='NOM :',text_color='white')
           self.nomField = field(self.panel,width=200,height=30,corner_radius=3,fg_color="#0A0707",textvariable=self.nom,text_color='white',border_width=0)
           self.labelContact = label(self.panel,text='Contact :',text_color='white')
           self.contactField = field(self.panel,width=200,height=30,corner_radius=3,fg_color="#0A0707",textvariable=self.contact,text_color='white',border_width=0)
           self.labelReseauSociaux = label(self.panel,text='Reseau Sociaux :',text_color='white')
           self.reseauSociauxField = field(self.panel,width=200,height=30,corner_radius=3,fg_color="#0A0707",textvariable=self.reseauSociaux,text_color='white',border_width=0)
           self.modifier.grid(row=0,column=0)
           self.labelP.grid(row=0,column=1)
           self.listeFournisseur.grid(row=1,column=1)
           self.labelNom.grid(row=2,column=0,padx=7,pady=7)
           self.nomField.grid(row=2,column=1,padx=7,pady=7)
           self.labelContact.grid(row=3,column=0,padx=7,pady=7)
           self.contactField.grid(row=3,column=1,padx=7,pady=7)
           self.labelReseauSociaux.grid(row=4,column=0,padx=7,pady=7)
           self.reseauSociauxField.grid(row=4,column=1,padx=7,pady=7)
           self.enregistrer.grid(row=5,column=1,padx=7,pady=7)
           self.supprimer.grid(row=5,column=0,padx=7,pady=7)
           self.panel.pack(pady=20,padx=20)
           
    def choisir(self):
        self.choix = Fournisseur.getFournisseur() 

    def fonctionChoisir(self,choice):
        self.choixCombo = choice
        self.ch = Fournisseur.getDataUpdate(choice)
        self.nom.set(self.ch[0])
        self.contact.set(self.ch[1])
        self.reseauSociaux.set(self.ch[2])
        
    def estNombre(self,chaine):
            for nbre in chaine:
                if not nbre.isnumeric():
                    return False
                
            return True
        
    def enregistrerP(self):
        nom = self.nom.get()
        contact = self.contact.get()
        reseau = self.reseauSociaux.get()    
        if self.estNombre(contact) and len(contact) == 10:
            fournisseur = Fournisseur(nom,contact,reseau)
            fournisseur.save()
            self.miseAField()  
        elif self.estNombre(contact) or len(contact) < 10 or len(contact)>10:
            msg = dialog(
                    width=320,height=200,title="Erreur!!!",message=f"Verifier {contact} :nombre de 10 chiffre sans caractere alphabetique",
                    option_1="D'accord",justify="center",icon="cancel"
            )
        
        
    def suppressionFournisseur(self):
        fichier = Path("data/fournisseur.xml")
        if fichier.exists():
            tree = ET.parse(fichier)
            root = tree.getroot()
            req = root.xpath(f".//fournisseur[Nom='{self.nom.get()}' and contact='{self.contact.get()}' and Reseau_sociau='{self.reseauSociaux.get()}']")[0]
            if len(req)!=0:
                msg = dialog(
                    width=320,height=200,title="Demande de confirmation",message="Voulez-vous supprimer ce fournisseur?",
                    option_1="confirmer",option_2="annuler",justify="center",icon="info"
                    )
                if msg.get() == "confirmer" :
                    root.remove(req)
                    tree.write("data/fournisseur.xml",encoding="utf-8",xml_declaration=True)
                    self.miseAField()
                    

                
    def miseAField(self):
        self.nom.set("")
        self.contact.set("")
        self.reseauSociaux.set("")  
        self.listeFournisseur.destroy()
        self.choisir()
        self.listeFournisseur = combobox(self.panel,width=200,height=30,corner_radius=4,justify='center',values=self.choix,variable=self.combo,command=self.fonctionChoisir)
        self.listeFournisseur.grid(row=1,column=1) 
    
    def modifFournisseur(self):
        Fournisseur.modifFournisseur(self.choixCombo,self.nom.get(),self.contact.get(),self.reseauSociaux.get()) 
        self.miseAField()             
    
