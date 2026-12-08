class IphoneX:
    def home(self):
        print("CLassic icon")

class Iphone17(IphoneX):
    def home(self):
        print("Current Generation, Fully Customized Icons")
        # To call the IphoneX feature --->>> use of super()
        super().home()

ipx = IphoneX()
ipx.home()

ip17 = Iphone17()
ip17.home()
