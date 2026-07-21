# Syntaxfel
Det uppstår när koden bryter mot Pythons grammatiska regler
if x == 5
    print(x) # saknar kolon eftetr if-satsen

# Logisk fel
Ett logiskt fel betyder att koden körs utan problem, men resultatet blir fel 
tal1 = 8
tal2 = 4
medelvärde = tal1 + tal2 / 2 # output-->10
print(medelvärde) 
#Det beräknar inte medelvärdet korrekt. pga prioriteringsregler
#Räknas division först: 8+(4/2)=10
#Då rätt version: 
tal1 = 8
tal2 = 4
medelvärde = (tal1 + tal2 )/ 2
print(medelvärde) # output-->6

# Runtime-fel
Programmet startar och körs, men kraschar under körning eftersom något oväntat händer

list =[10 , 20 , 30]
print (list[5]) # index 5 finns inte