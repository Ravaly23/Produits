from customtkinter import CTkToplevel as win ,CTkLabel as label ,CTkFrame as panel,CTkEntry as field,StringVar,CTkButton as btn,CTkImage as img
from PIL import Image
from customtkinter import CTkComboBox as combobox
from src.model.Produit import Produit
from src.model.Fournisseur import Fournisseur
from CTkMessagebox import CTkMessagebox as dialog
class AjoutProduit(win):
    def __init__(self, *args,actualiser,fg_color = None, **kwargs):
        super().__init__(*args, fg_color=fg_color, **kwargs)
        self.formulaireAjout()
        self.resizable(False,False)
        self.title('Ajout des produits')
        self.actualiser = actualiser
        
    def formulaireAjout(self):         
           self.nom = StringVar()
           self.categorie = StringVar()
           self.prix = StringVar()
           self.quantite = StringVar()
           self.fournisseur = StringVar()
           self.panel = panel(self,width=600,height=400,corner_radius=0.9)
           self.save = img(
                light_image=Image.open("icone/save.png"),
                dark_image=Image.open("icone/save.png"),
                size=(20,20)            
            )
           self.enregistrer = btn(self.panel,width=200,height=30,corner_radius=4,text='enregistrer',command=self.enregistrerP,fg_color="#2ECC71",image=self.save)
           self.labelP = label(self.panel,text='Ajout des produits',text_color='white')
           self.labelNom = label(self.panel,text='NOM :',text_color='white')
           self.nomField = field(self.panel,width=200,height=30,corner_radius=3,fg_color="#0A0707",textvariable=self.nom,text_color='white',border_width=0)
           self.labelCategorie = label(self.panel,text='Categories :',text_color='white')
           self.categorieField = field(self.panel,width=200,height=30,corner_radius=3,fg_color="#0A0707",textvariable=self.categorie,text_color='white',border_width=0)
           self.labelQuantite = label(self.panel,text='Quantite :',text_color='white')
           self.quantiteField = field(self.panel,width=200,height=30,corner_radius=3,fg_color="#0A0707",textvariable=self.quantite,text_color='white',border_width=0)
           self.labelPrix = label(self.panel,text='Prix :',text_color='white')
           self.prixField = field(self.panel,width=200,height=30,corner_radius=3,fg_color="#0A0707",textvariable=self.prix,text_color='white',border_width=0)
           self.labelFournisseur = label(self.panel,text='Fournisseur :',text_color='white')
           self.valeur = Fournisseur.getFournisseur()
           self.fournisseurField = combobox(self.panel,width=200,height=30,corner_radius=3,fg_color="#0A0707",border_width=0,variable=self.fournisseur,values=self.valeur) #command=self.affiche
           self.labelP.grid(row=0,column=1)
           self.labelNom.grid(row=1,column=0,padx=7,pady=7)
           self.nomField.grid(row=1,column=1,padx=7,pady=7)
           self.labelCategorie.grid(row=2,column=0,padx=7,pady=7)
           self.categorieField.grid(row=2,column=1,padx=7,pady=7)
           self.labelQuantite.grid(row=3,column=0,padx=7,pady=7)
           self.quantiteField.grid(row=3,column=1,padx=7,pady=7)
           self.labelPrix.grid(row=4,column=0,padx=7,pady=7)
           self.prixField.grid(row=4,column=1,padx=7,pady=7)
           self.labelFournisseur.grid(row=5,column=0,padx=7,pady=7)
           self.fournisseurField.grid(row=5,column=1,padx=7,pady=7)
           self.enregistrer.grid(row=6,column=1,padx=7,pady=7)
           self.panel.pack(pady=20,padx=20)
          
          
    def estNombre(self,chaine):
            for nbre in chaine:
                if not nbre.isnumeric():
                    return False
                
            return True       
        
    def enregistrerP(self):
        if self.estNombre(self.quantite.get()) and self.estNombre(self.prix.get()):
            produit = Produit(self.nom.get(),self.categorie.get(),self.quantite.get(),self.prix.get(),self.fournisseur.get())
            msg = dialog(title="Enregistrement",message="Enregistrement reussie",justify='center',option_1="Okay")
            produit.save()
            self.actualiser()
        else :
            msg = dialog(title="Erreur",message=f"Erreur :\n{self.quantite.get()} doit etre un nombre \n{self.prix.get()} doit etre un nombre",
                         justify='center',option_1="Okay",icon="cancel")
            
        
        
    
    # def affiche(self,choice):#si on lie la combobox avec un event on utilise on met dans command=affiche
    #     print(choice)
    #     print(self.fournisseur.get())   #pareil
        
    
              