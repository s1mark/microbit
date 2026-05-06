# Mi történjen, ha megnyomjuk az 'A' gombot
def a():
    # Számolunk 0-tól 9-ig
    for i in range(10):
        # Megnézzük, hogy a szám osztható-e 3-mal
        if i % 3 == 0:
            basic.show_number(i)
        else:
            # Ha nem osztható, töröljük a képernyőt és rakunk egy pontot középre
            basic.clear_screen()
            led.plot(2, 2)
        
        # Várunk egy kicsit (fél másodperc)
        basic.pause(500)
    
    # A végén töröljük a képernyőt és megrajzoljuk a nagy X-et pontról pontra
    basic.clear_screen()
    
    # Bal felső saroktól indulva rajzolunk
    led.plot(0, 0)
    led.plot(4, 0)
    led.plot(1, 1)
    led.plot(3, 1)
    led.plot(2, 2) # Ez a közepe
    led.plot(1, 3)
    led.plot(3, 3)
    led.plot(0, 4)
    led.plot(4, 4)

# Itt mondjuk meg a gépnek: ha az 'A' gombot nyomják, indítsd el az 'a' részt
input.on_button_pressed(Button.A, a)

# Ha a 'B' gombot nyomják, akkor is csinálja ugyanazt, mint az 'A' gombnál
def b():
    a()
input.on_button_pressed(Button.B, b)
