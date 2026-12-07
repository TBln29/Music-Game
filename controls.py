import keyboard 



class mouvement:
    def left(self):

    def right(self):

    def jump(self):

    def crouch(self):

while True:
    try:  
        if keyboard.is_pressed('w'): 
            mouvement.jump()
            break
        if keyboard.is_pressed('a'): 
                    mouvement.left()
                    break
        if keyboard.is_pressed('d'): 
                    mouvement.right()
                    break
        if keyboard.is_pressed('s'): 
                    mouvement.crouch()
                    break
    except:
        break