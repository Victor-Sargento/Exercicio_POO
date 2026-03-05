#Criando a classe
class Aviao ():

    #Criando os atributos e métodos
    def __init__ (self, modelo, nome_piloto, horario_voo):
        self.modelo = modelo
        self.nome_piloto = nome_piloto
        self.horario_voo = horario_voo

    #Criando a função de verificação do modelo do avião   
    def verificar_modelo (self):  
        if self.modelo == "Boeing 777":
            return f"{self.modelo} é de grande porte."
        
        elif self.modelo == "Airbus A380":
            return f"{self.modelo} é de grande porte."

        else:
            return f"{self.modelo} não é de grande porte, ou não foi identificado."
        
     #Criando a função de verificação do piloto 
    def vericar_piloto (self):
        if self.nome_piloto == "Victor Hugo":
            return f"O {self.nome_piloto} está qualificado a pilotar aviões de grande porte"
        else:
            return f"O {self.nome_piloto} não está qualificado a pilotar aviões de grande porte"
        
    #Criando a função de verificar o horário do voo
    def verificar_horarioVOO (self):
        if self.horario_voo <= 12.00:
            return f"O voo ocorrerá pela manhã"
        elif self.horario_voo >= 12.01 and self.horario_voo>= 17.59:
            return f"O voo ocorrerá pela tarde"
        else:
            return f"O voo ocorrerá a noite"
        
#Criando os objetos 
Aviao1 = Aviao ("Boeing 777", "Victor Hugo", 12.00)
Aviao2 = Aviao ("Cirrus SR22", "Feanor", 22.00)
Aviao3 = Aviao ("F22 Raptor", "Bruno", 00.00)

#Imprimindo resultados
print()
print(Aviao1.vericar_piloto())
print(Aviao1.verificar_modelo())
print(Aviao1.verificar_horarioVOO())
print()
print(Aviao2.vericar_piloto())
print(Aviao2.verificar_modelo())
print(Aviao2.verificar_horarioVOO())
print()
print(Aviao3.vericar_piloto())
print(Aviao3.verificar_modelo())
print(Aviao3.verificar_horarioVOO())
print()





