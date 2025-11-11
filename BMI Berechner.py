#Eingabe
gewicht = float(input('Körper Gewicht (in kg): '))
groeße = float(input('Körpergröße (in m): '))
#Verarbeitung
BMI = gewicht / (groeße * groeße)
#Ausgabe
print('Der BMI beträgt:' ,BMI)
