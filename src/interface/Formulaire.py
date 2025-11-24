from customtkinter import CTk as fenetre ,CTkFrame as panel ,CTkEntry as txtfield,StringVar,CTkLabel as label,CTkButton as bouton
from CTkMessagebox import CTkMessagebox
from src.interface.ValyEntrepise import ValyEntrepise

class Formulaire(panel):
    def __init__(self,master, fg_color = None, **kwargs):
        super().__init__(fg_color, **kwargs)
        self.initApplication()

     
    def initApplication(self):
        self.nomUser = "Admin"
        self.mdp = "admin"
        self.valUsername = StringVar()
        self.valMdp = StringVar()
        self._set_appearance_mode("dark")
        self._username =  txtfield(
            self,width=140,height=28,corner_radius=5,bg_color="transparent",fg_color="#3D3838",
            textvariable=self.valUsername,border_color="gray"
            )
        self._mdp =  txtfield(
            self,width=140,height=28,corner_radius=5,bg_color="transparent",fg_color="#3D3838",
            textvariable=self.valMdp,border_color="gray",show="*"
            )       
        self._connect = bouton(self,width=140,height=28,corner_radius=5,text="Se connecter",cursor='arrow',command=self.seConnecter) 
        self._labelU = label(self,width=10,text_color="#ffffff",text = "Nom d'utilisateur")
        self._labelM = label(self,width=10,text_color="#ffffff",text = "Mots de pass")
        
        self._labelU.grid(column=0,row=0,ipadx=10,ipady=5,padx=20,pady=10)
        self._username.grid(column=1,row=0,ipadx=10,ipady=5,padx=20,pady=10)
        self._labelM.grid(column=0,row=1,ipadx=10,ipady=5,padx=20,pady=10)
        self._mdp.grid(column=1,row=1,ipadx=10,ipady=5,padx=20,pady=10)
        self._mdp.grid(column=1,row=1,ipadx=10,ipady=5,padx=20,pady=10)
        self._connect.grid(row=2,column=1,ipadx=10,ipady=5,padx=20,pady=10)
        
        
    def seConnecter(self):
        if self.nomUser == self.valUsername.get() and self.mdp == self.valMdp.get():
            msg = CTkMessagebox(
                width=400,height=200,title='Information',message="Connecté avec succès",
                icon="info",option_1="Annuler" ,option_2="poursuivre",justify="center"
            )
            if msg.get() == "poursuivre":
                self.master.setPanel(ValyEntrepise(master=self.master))              
        else:
            msg = CTkMessagebox(
                width=400,height=150,title='Erreur',message="Nom d'utilisateur ou mots de pass incorrect",
                icon="warning",option_1="Okay,d'accord" ,justify="center"
            )
            
  
        
        
        

    