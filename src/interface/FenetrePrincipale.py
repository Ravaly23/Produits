from customtkinter import CTk as fenetre 

class FenetrePrincipale(fenetre):
    def __init__(self, fg_color = None,**kwargs):
        super().__init__(fg_color ,**kwargs)
        self.wm_geometry("1280x800")
        from src.interface.Formulaire import Formulaire
        self.__panel = Formulaire(master=self)
        self.__panel.place(
            relx=0.5,#position relative x 50% 
            rely=0.5,#position relative y 50% 
            anchor="center" #aligner le centre du panneau au pt (0.5,0.5):faire du centre pt de reference et non coin superieeur gauche
            )
                           
    def getPanel(self):
        return self.__panel
    
    def setPanel(self,panel):
        if self.__panel:
            self.__panel.destroy() 
        self.__panel = panel
        self.getPanel().pack(side='top',pady=100)
        

