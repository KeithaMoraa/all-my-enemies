import time

def my_enemies_lyrics():
    lyrics = [
        (0, "Ghai! They will never be in my life"),  #1
        (3, "Let me sing, let me sing"),  #2
        (2, "Sing a song of victory"),  #3
        (2, "Prepare a supper for me right before my enemies"),  #4
        (3, "They Judas be"),#5
        (1, "Tryna kiss me on my cheek"),  #5
        (1.8, "They will never steal my shine"),  #6
        (2.5, "Wanapanga njama"),  #7
    ]
    
    for delay, line in lyrics:
        time.sleep(delay)
        print(line)
       
if __name__ == "__main__":
    my_enemies_lyrics()