from customtkinter import CTkFrame as panel,CTkComboBox as combobox,CTkLabel as label,CTkButton as btn,StringVar
from tkinter.ttk import Treeview as tableau,Style as st ,Scrollbar as scroll
from src.model.Rapport import Rapport
from tkinter.filedialog import asksaveasfilename
from CTkMessagebox import CTkMessagebox as dialog


class RapportFenetre(panel):
    def __init__(self, master, width = 200, height = 200, corner_radius = None, border_width = None, bg_color = "transparent", fg_color = None, border_color = None, background_corner_colors = None, overwrite_preferred_drawing_method = None, **kwargs):
        super().__init__(master, width, height, corner_radius, border_width, bg_color, fg_color, border_color, background_corner_colors, overwrite_preferred_drawing_method, **kwargs)
        self.rapport = Rapport()
        self.combo = StringVar()
        self.fonctionnalite()
        self.tableau()
        self.btn()
        self.btn_panel_retour()

        
        
    def fonctionnalite(self):
        valeur = ('Annuel','Trimestriel')
        self.panelF = panel(self,width=800,height=200,corner_radius=2)  
        self.labl = label(self.panelF,text='Rapport A generer :',text_color='white') 
        self.combobox = combobox(self.panelF,width=200,height=30,corner_radius=0.6,fg_color="#0A0707",values=valeur,variable=self.combo,command=self.choisir)
        self.combobox.grid(row=0,column=1,padx=5)
        self.labl.grid(row=0,column=0)
        self.panelF.pack(pady=5)
        
    def tableau(self):
        self.panelTab = panel(self,width=800,height=300,corner_radius=2)
        self.tab = tableau(
            self.panelTab,columns=('Categorie','Total des quantites','valeur(Ar)','nombres des produits'),
            displaycolumns=('Categorie','Total des quantites','valeur(Ar)','nombres des produits'),
            show='headings',selectmode='browse',
            height=15,style='mon_tableau.Treeview'
            )
        self.styleTableau()
        self.tab.heading('Categorie',text='Categorie',anchor='center')
        self.tab.heading('Total des quantites',text='Total des quantites',anchor='center')
        self.tab.heading('valeur(Ar)',text='Valeur(Ar)',anchor='center')
        self.tab.heading('nombres des produits',text='Nombres des produits',anchor='center')
        self.tab.grid(row=0, column=0, sticky='nsew', padx=(7, 0), pady=7)
        self.scroll.grid(row=0, column=1, sticky='ns', padx=(0, 7), pady=7)
        self.panelTab.pack(pady=5)
        
        
    def styleTableau(self):
        self.style = st(self.master)
        self.scroll = scroll(self.panelTab,orient="vertical", command=self.tab.yview) #objet scroll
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
        
    def btn(self):
        self.panelBtn = panel(self,width=800,height=300,corner_radius=2)  
        self.exporterJson = btn(self.panelBtn,width=140,height=30,corner_radius=2,fg_color="#2ECC71",text='Exporter en Json',command=self.exporterJSON)
        self.exporterPdf = btn(self.panelBtn,width=140,height=30,corner_radius=2,fg_color="#2ECC71",text='Exporter en Pdf',command=self.exporterPDF)
        self.exporterPdf.grid(row=0,column=0,padx=5)
        self.exporterJson.grid(row=0,column=1,padx=5)
        self.panelBtn.pack(pady=4)   
    
    def btn_panel_retour(self):
        self.panel_retour = panel(self,width=800,height=300,corner_radius=2) 
        self.btn_retour = btn(self.panel_retour,width=200,height=30,text="retour",cursor='arrow',command=self.retour_valy_entreprise)   
        self.btn_retour.pack(pady=4)
        self.panel_retour.pack(pady=15)
                
    def choisir(self,choice):
        effacer = self.tab.get_children()
        for item in effacer:
            self.tab.delete(item) 
        if choice == 'Annuel' :            
            for categorie,donnee in self.rapport.rapportAnnuel().items():
                self.tab.insert(parent='',index='end',values=(f"{categorie}",f"{donnee['total_quantite']}",f"{donnee['valeur_stock']}",f"{donnee['nombre_produit']}")) 
        
        elif choice == 'Trimestriel':  
            for categorie,donnee in self.rapport.rapportTrimestriel().items():
                self.tab.insert(parent='',index='end',values=(f"{categorie}",f"{donnee['total_quantite']}",f"{donnee['valeur_stock']}",f"{donnee['nombre_produit']}")) 
                
    def exporterPDF(self):
        filename = asksaveasfilename(title='Emplacement de fichier',filetypes=[("PDF","*.pdf")],defaultextension='.pdf')
        if self.rapport.genererPdf(choix=self.combo.get(),nomFichier=filename):
            msg = dialog(
                width=450,height=200,title="Information",message=f"Enregistrement reussie dans {filename}",
                justify='center',option_1="Confirmer",icon='info'
            )
        else:
             msg = dialog(
                width=350,height=200,title="Information",message=f"Erreur fichier non-sauvegarde",
                justify='center',option_1="Confirmer",icon='warning'
            )   
             
    def exporterJSON(self):
        filename = asksaveasfilename(title='Emplacement de fichier',filetypes=[("JSON","*.json")],defaultextension='.json')            
        self.rapport.genererJson(choix=self.combo.get(),nomF=filename)
        msg = dialog(
                width=450,height=200,title="Information",message=f"Enregistrement reussie dans {filename}",
                justify='center',option_1="Confirmer",icon='info'
            )
        
    def retour_valy_entreprise(self):
        from src.interface.ValyEntrepise import ValyEntrepise
        self.master.setPanel(ValyEntrepise(master=self.master))

        
                
        
