import time


morado = '\033[95m'
azul = '\033[94m'

def printLyrics(texto, time_total_for_text, salto_linea, color, time_await): 
    tiempo_de_esper_por_letra = time_total_for_text / len(texto)
    print(color, end='')
    for letra in texto:
        time.sleep(tiempo_de_esper_por_letra)
        print(letra, end='', flush=True)
    if salto_linea:
        print()
    if time_await:
        time.sleep(time_await)
    print('\033[0m', end='')  

if __name__ == "__main__":

    letra = [
        
        
        
        ("But if you're too drunk to drive", 2, azul, True, 0.4),  
        ("And the music is right", 2, azul, True, 0.6), 
        ("She might let you stay", 1.8, morado, True, 0.4),  
        ("But just for the night", 2, morado, True, 0.2),  
        
        
        ("And if she grabs for your hand", 2, azul, True, 0.4),  
        ("And drags you along", 1.2, azul, True, 0.6),  
        ("She might want a kiss before the end of this song", 3, morado, True, 0.4),  
        ("Because love", 0.8, morado, True, 2.5),
        ("Can burn like a cigarette ", 4, morado, True, None),  
    ]
    

    time.sleep(2.0)
    
    for texto, time_total_for_text, color, salto_linea, time_await in letra:
        if texto == "":  
            time.sleep(time_total_for_text)
        else:
            printLyrics(texto, time_total_for_text, salto_linea, color, time_await)
    
    
    