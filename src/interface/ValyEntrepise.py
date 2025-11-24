from customtkinter import CTkFrame as panel,CTkButton as btn,CTkEntry as field,StringVar,CTkFont as font,CTkImage as img
from CTkMessagebox import CTkMessagebox as dialog
from tkinter.ttk import Treeview as tableau , Style as st,Scrollbar as scroll
from tkinter import Text
from src.interface.AjoutProduit import AjoutProduit
from src.interface.AjoutFournisseur import AjoutFournisseur
from src.model.Produit import Produit
from PIL import Image
from src.interface.ModifProduit import ModificationProduit

from pathlib import Path
import lxml.etree as ET

class ValyEntrepise(panel):
    def __init__(self,master,fg_color =None, **kwargs):
        super().__init__(fg_color, **kwargs)
        self._set_appearance_mode("dark")
        self.initialisation(master)
        self.info = ''
        
    def initialisation(self,master):
        self.master = master
        self.barreRecherche()
        self.tableau()
        self.fonctionnalite()
            
    def barreRecherche(self):
        self.search = StringVar()
        self.panelR = panel(self,height=200,width=1280,border_width=0.5,corner_radius=0.5)
        self.recherche =  field(self.panelR,width=200,height=30,textvariable=self.search,corner_radius=3,border_width=1)
        self.btnSearch = btn(self.panelR,width=200,height=30,text="rechercher",cursor='arrow',command=self.recherche_produit)
        # self.actualise = btn(self.panelR,width=200,height=30,text="actualiser",cursor='arrow' ,command=self.miseAjourTableau)
        self.recherche.grid(column=0,row=0,pady=10,padx=10)
        self.btnSearch.grid(column=3,row=0,pady=10,padx=10)
        # self.actualise.grid(row=0,column=5,pady=10,padx=10)
        self.panelR.pack(pady=15)
       
    def tableau(self):
        self.panelT = panel(self,height=600,width=800,border_color="white",border_width=0.5,corner_radius=0.5)       
        self.tab = tableau(self.panelT,columns=['Nom','Catégories','Quantité','Prix','Fournisseur'],
                           show='headings',selectmode='browse',displaycolumns=['Nom','Catégories','Quantité','Prix','Fournisseur'],
                           height=15,style='mon_tableau.Treeview'
                           )
                
        self.styleTableau()
        self.tab.heading('Nom',text='Nom',anchor='center')
        self.tab.heading('Catégories',text='Catégories',anchor='center')
        self.tab.heading('Quantité',text='Quantité',anchor='center')
        self.tab.heading('Prix',text='Prix(Ar)',anchor='center')
        self.tab.heading('Fournisseur',text='Fournisseur',anchor='center')
        self.donneTab()
        # Place le Treeview à gauche
        self.tab.grid(row=0, column=0, sticky='nsew', padx=(7, 0), pady=7)
        self.tab.bind('<<TreeviewSelect>>',self.recupTab) 
        # on lie self.tab(click gauche une fois) avec 
        # la methode recupTab ceux qui implique qu'on ajoute event 
        # au param de recupTab pour que ca soit vraiment un event du treeview
         # Place le Scrollbar à droite, s'étirant verticalement
        self.scroll.grid(row=0, column=1, sticky='ns', padx=(0, 7), pady=7)
        self.panelT.pack(pady=15,padx=15)
        
    def styleTableau(self):
        self.style = st(self.master)
        self.scroll = scroll(self.panelT,orient="vertical", command=self.tab.yview) #objet scroll
        self.scroll.config(command=self.tab.yview)
        self.tab.config(yscrollcommand=self.scroll.set)
        self.style.theme_use('clam')
        self.style.configure('Treeview',
               background="#141414",       # Couleur de fond (arrière-plan)
               foreground="white",         # Couleur du texte
               rowheight=25,               # Hauteur des lignes
               fieldbackground="#D3D3D3",  # Couleur de fond de la zone (moins efficace que 'background')
               font=('Arial', 13),
               pady=10
            )
        self.style.configure("Treeview.Heading",
               font=('Arial', 13, 'bold'), # Police et gras
               background="black",     # Couleur de fond des en-têtes
               foreground="white"           # Couleur du texte des en-têtes
            )  
        
    def donneTab(self):
        #donnee des produits
        pro = Produit.getAllProduct()
        if pro :
            for produit in pro:
                self.tab.insert(parent="",index="end",values=(f"{produit[0]}",f"{produit[1]}",f"{produit[2]}",f"{produit[3]}",f"{produit[4]}"))
            
            
    def recupTab(self,event):
        self.idTab = self.tab.selection()
        # for info in self.tab.item(idTab,"values"):
        #     print(info)
        self.info = self.tab.item(self.idTab,"values")
    def fonctionnalite(self):
        self.panelF = panel(self,height=140,width=800,border_width=0.5,corner_radius=1)  
        self.iconeBtn()
        self.ajoutProduit = btn(self.panelF,width=140,height=30,text="ajouter",command=self.afficherAjoutProduit,image=self.add,fg_color="#2ECC71") 
        self.modifierProduit = btn(self.panelF,width=140,height=30,text="modifier",image=self.update,fg_color="#F39C12",command=self.modifProduit)
        self.supprimerProduit = btn(self.panelF,width=140,height=30,text="supprimer",image=self.delete,fg_color="#C0392B",command=self.supProduit)
        self.fournisseur = btn(self.panelF,width=140,height=30,text="Gerer fournisseurs",command=self.gererFournisseur,image=self.gerer,fg_color="#3498DB")
        self.rapport = btn(self.panelF,width=140,height=30,text="Generer le rapport",command=self.genererRapport,fg_color="#3498DB")
        self.ajoutProduit.grid(row=0,column=0,padx=10,pady=6)
        self.modifierProduit.grid(row=0,column=1,padx=10,pady=6)
        self.supprimerProduit.grid(row=0,column=2,padx=10,pady=6)
        self.fournisseur.grid(row=0,column=3,padx=10,pady=6)
        self.rapport.grid(row=0,column=4,padx=10,pady=6)
        self.panelF.pack(pady=5) 
    
    def iconeBtn(self):
            self.add = img(
                light_image=Image.open("icone/add.png"),
                dark_image=Image.open("icone/add.png"),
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
            self.gerer = img(
                light_image=Image.open("icone/setting.jpg"),
                dark_image=Image.open("icone/setting.jpg"),
                size=(20,20)            
            )
        
    def afficherAjoutProduit(self):
        self.win = AjoutProduit(actualiser=self.miseAjourTableau)    
        
    def gererFournisseur(self):
        self.win = AjoutFournisseur()    
         
    def modifProduit(self):
        if self.info:
            (nom,categorie,qte,prix,fournisseur) = self.info
            produit = {
                "NOM" : nom,
                "CATEGORIE" : categorie,
                "QUANTITE" : qte,
                "PRIX" : prix,
                "FOURNISSEUR" : fournisseur
            }
            # print(produit['NOM'])
            modif = ModificationProduit(descriptions=produit,actualiser=self.miseAjourTableau)
            
    def supProduit(self) :
        if self.info is not None:
            Produit.supprimerProduit(self.info)
            self.miseAjourTableau()
            
    def miseAjourTableau(self):
        effacer = self.tab.get_children()
        for item in effacer:
            self.tab.delete(item)
            
        self.donneTab()   
        
    def recherche_produit(self):            
        fichier = Path("data/produit.xml")
        if fichier.exists():
            tree = ET.parse(fichier)
            root = tree.getroot()
            req = f".//produit"
            exeReq = root.findall(req)
            produit_trouve = {
            }
            i = 1
            for produits in exeReq:
                if self.search.get().lower() in produits.find('nom').text.lower():                   
                    recupFournisseur = f".//fournisseur[@id='{produits.get('idFournisseur')}']"
                    fichier2 = Path("data/fournisseur.xml")
                    exeRecupFournisseur = ET.parse(fichier2).getroot().find(recupFournisseur)
                    produit_trouve[i] = {
                            'nom': f"{produits.find('nom').text}",
                            'categorie': f"{produits.find('categorie').text}",
                            'quantite': f"{produits.find('quantite').text}",
                            'prix': f"{produits.find('prix').text}",
                            'fournisseur': f"{exeRecupFournisseur.find('Nom').text}"
                    }
                    i += 1
            
            if len(produit_trouve) > 0:
                    effacer = self.tab.get_children()
                    for item in effacer:
                          self.tab.delete(item) 
                          
                    for iteration,produit_r in produit_trouve.items():
                        self.tab.insert(parent='',
                                        index='end',
                                        values=(f"{produit_r['nom']}",f"{produit_r['categorie']}",
                                                f"{produit_r['quantite']}",f"{produit_r['prix']}",
                                                f"{produit_r['fournisseur']}")
                                        )
            else :
                msg = dialog(title="Information",message=f"{self.search.get()} est introuvable!!!!")  
        
    def genererRapport(self):
        # rap =  RapportFenetre() 
        from src.interface.RapportFenetre import RapportFenetre
        self.master.setPanel(RapportFenetre(master=self.master))   

        
   