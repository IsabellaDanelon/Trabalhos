class Veiculo ():
    def __init__ (self,modelo,ano,preco):
        self.modelo = modelo
        self.ano = ano
        self.preco = preco
    def calcular_imposto (self):
        return self.preco *10.0/100.0
        
class Carro (Veiculo):
    def __init__ (self,modelo,ano,preco,marca):
        super().__init__ (modelo,ano,preco)
        self.marca = marca
    def desconto(self):
        return self.preco *5.0/100.0
        
class Moto (Veiculo):
    def __init__ (self,modelo,ano,preco,cilindrada):
        super().__init__ (modelo,ano,preco)
        self.cilindrada = cilindrada
    def calcular_imposto(self):
        return self.preco *5.0/100.0
        
kwid = Carro ("kwid",2017,67000,"renault")
honda = Moto ("honda",2018,30000,132)
print (kwid.calcular_imposto())
print (honda.calcular_imposto())
