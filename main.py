# Del 2- Undantagshantering med try/except
try :
    tal = int(input ("Skriv ett tal :"))
    resultat = 100 /tal
    print("Resultatet är :" , resultat)
except ZeroDivisionError:
    print("Fel : Du kan inte dela med noll.")
except ValueError:
    print("Fel : Skriva ett heltal , inte text.")

# try-blocket innehåller kod som kan orsaka fel
# Om ett fel inträffar , python hoppar direkt till except-block
# Man kan hantera felet på ett kontrollerat sätt, t.x visa ett meddelande istället programmet kraschar

#Del 3
# # Börja programmet

# # Fråga användaren: "Skriv din ålder"
# # Om inmatningen inte är ett tal
# #     Skriv ut "Fel: Du måste skriva ett tal"
# # Annars
# #     Om åldern är 18 eller äldre
# #         Skriv ut "Du är vuxen"
# #     Annars om åldern är mellan 13 och 17
# #         Skriv ut "Du är tonåring"
# #     Annars om åldern är under 13
# #         Skriv ut "Du är barn"

# # Slut på programmet