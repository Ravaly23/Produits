from customtkinter import CTkToplevel as win ,CTkLabel as label ,CTkFrame as panel,CTkEntry as field,StringVar,CTkButton as btn,CTkImage as img
from PIL import Image
from customtkinter import CTkComboBox as combobox
from src.model.Produit import Produit
from src.model.Fournisseur import Fournisseur
from CTkMessagebox import CTkMessagebox as dialog
class ModificationProduit(win):
    def __init__(self, *args,descriptions,actualiser,fg_color = None, **kwargs):
        super().__init__(*args, fg_color=fg_color, **kwargs)
        self.formulaireAjout(descriptions)
        self.resizable(False,False)
        self.title('Modification des produits')
        self.actualiser = actualiser
        
        
    def formulaireAjout(self,descriptions):         
           self.nom = StringVar()
           self.categorie = StringVar()
           self.prix = StringVar()
           self.quantite = StringVar()
           self.fournisseur = StringVar()
           self.descriptions = descriptions
           self.panel = panel(self,width=600,height=400,corner_radius=0.9)
           self.save = img(
                light_image=Image.open("icone/update.png"),
                dark_image=Image.open("icone/update.png"),
                size=(20,20)            
            )
           self.infoAmettreAjour()
           self.modifier = btn(self.panel,width=200,height=30,corner_radius=4,text='modifier',command=self.modifierP,fg_color="#F39C12",image=self.save)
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
           self.modifier.grid(row=6,column=1,padx=7,pady=7)
           self.panel.pack(pady=20,padx=20)
           
    def infoAmettreAjour(self):
        # print(self.descriptions)
        self.nom.set(self.descriptions['NOM'])
        self.categorie.set(self.descriptions['CATEGORIE'])
        self.prix.set(self.descriptions['PRIX'])
        self.quantite.set(self.descriptions['QUANTITE'])
        self.fournisseur.set(self.descriptions['FOURNISSEUR'])
        
               
    def modifierP(self):
        info = [self.nom.get(),self.categorie.get(),self.quantite.get(),self.prix.get(),self.fournisseur.get()]
        msg = dialog(
            width=350,height=200,title="Confirmation de modification",message=f"Voulez-vous vraiment le modifier?",
            option_1="confirmer",option_2="annuler"
        )
        if msg.get() == "confirmer" :
            Produit.modifProduit(self.descriptions,info)
            self.destroy()
            self.actualiser()
        