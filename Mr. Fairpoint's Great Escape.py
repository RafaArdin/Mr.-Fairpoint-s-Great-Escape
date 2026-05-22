#Mr Fairpoint's Escape 

#import tkinter and set up window size and title
import tkinter

window=tkinter.Tk()
window.geometry("1024x1024")
window.title("Mr. Fairpoint`s Great Escape")
        
def move(event): 
    global x,y,d,n,p #to interact with variables in the global scope and output them as global scope as well
    #activate win screen when Mr. fairpoint meets Ms. fairpoint
    if 920<= x <= 1120 and 670 <= y <= 820: #Meet with Ms. Fairpoint
        win()
    #Boundary if statements that activate if the player goes outside of the provided canvas
    if y <= 20: #Upper boundary
        lost()
    if y >= 790: #Lower boundary
        lost()
    if x <= 15: #Left boundary
        lost()
    if x >= 1015: #Right boundary
        lost()
    #Blue level boundaries that divide between the three levels
    if x <= 949 and 181 <= y <= 281: #top blue level border
        hit()
    if 75 <= x <= 1024 and 442 <= y <= 532: #lower blue border
        hit()
    #L1.1 (Level 1, obstacle 1), L is short for level, this function calls the corresponding game over screen when Mr. Squiggles struck a wall
    if 125<= x <= 297 and 0 <= y <= 170: 
        hit() 
    #L1.2
    if 375<= x <= 525 and 40 <= y <= 206:
        hit()
    #L1.3
    if 580<= x <= 949 and 0 <= y <= 150:
        hit()
    #L2 obstacles
    if 200<= y <= 340: #since the top obstacles on level 2 are on the same y axis, we just need to trigger hit() on the x axis where the obstacle is present
        if 560 <= x <= 840: #L2.1
            hit()
        if 380 <= x <= 520: #L2.2
            hit()
        if 80 <= x <= 320: #L2.3
            hit()
    if 360<= y <= 480: #since the lower obstacles on level 2 are on the same y axis, we just need to trigger hit() on the x axis where the obstacle is present
        if 560 <= x <= 840: #L2.4
            hit()
        if 380 <= x <= 520: #L2.5
            hit()
        if 80 <= x <= 320: #L2.6
            hit()
    #L3 obstacles
    if 590 <= y <= 732: #same idea as in level 2
        if 0 <= x <= 120: #L3.1
            hit()
        if 180 <= x <= 320: #L3.2
            hit()
        if 380 <= x <= 520: #L3.3
            hit()
        if 560 <= x <= 840: #L3.4
            hit()
    #functions to activate game over screen if Mr. Squiggles hits 
    if tx1-30 <= x <= tx1+30 and ty1-30 <= y <= ty1+30: #when variable x or y which shows player coordinates is near enough to the coordinates of the first gangster (tx1,ty1), the if statement will trigger a game over screen
        hitthief()
    if L3tx1-30 <= x <= L3tx1+30 and L3ty1-30 <= y <= L3ty1+30: #when variable x or y which shows player coordinates is near enough to the coordinates of the first gangster (tx1,ty1), the if statement will trigger a game over screen
        hitthief()
    if L3tx2-30 <= x <= L3tx2+30 and L3ty2-30 <= y <= L3ty2+30: #when variable x or y which shows player coordinates is near enough to the coordinates of the first gangster (tx1,ty1), the if statement will trigger a game over screen
        hitthief()
    if L3tx3-30 <= x <= L3tx3+30 and L3ty3-30 <= y <= L3ty3+30: #when variable x or y which shows player coordinates is near enough to the coordinates of the first gangster (tx1,ty1), the if statement will trigger a game over screen
        hitthief()
    #events to move the rectangle and face when the corresponding key is pressed
    if event.keysym == "Up":
        canvas.move(FAIRPOINT,0,n)
        canvas.move(face,0,n)
        y=y-d
    if event.keysym == "Down":
        canvas.move(FAIRPOINT,0,p)
        canvas.move(face,0,p)
        y=y+d
    if event.keysym == "Left":
        canvas.move(FAIRPOINT,n,0)
        canvas.move(face,n,0)
        x=x-d
    if event.keysym == "Right":
        canvas.move(FAIRPOINT,p,0)
        canvas.move(face,p,0)
        x=x+d
        
def hit(): #display game over screen when player hits a wall
     canvas.create_rectangle(0,0,1024,1024,fill="#b22c12") #the rectangle covers the entire screen to force the player to restart the game to continue
     canvas.create_text(600,100,text="YOU LOSE!",fill="white",font=("",30))  
     canvas.create_text(400,200,text="MR FAIRPOINT STRUCK A WALL!!! TRY AGAIN!",fill="white",font=("",17))  
     canvas.create_text(600,300,text='(#);ᯅ; ) "IT HURTS!"',fill="white",font=("",20))
     window.unbind("<KeyPress>") # window.unbind allows the program to stop a key that currently binding, and in this program we use the window.bind("<KeyPress>",move), after the game over screen appears, the player can no longer move Mr. Fairpoint
     #Players used to be able to cheat simply by moving Mr. Fairpoint to Ms. Fairpoint after the game over screen activates, using this window.unbind, Mr. Faipoint cannot move after a game over and thus the player must restart the game
     #window.unbind is applied to every game over and win screen so that the result of the game cannot change after the player has won or lost

def lost(): #display game over screen when player goes out of the canvas
    canvas.create_rectangle(0,0,1024,1024,fill="#b22c12")
    canvas.create_text(600,100,text="YOU WENT OUT OF BOUNDS!",fill="white",font=("",30))  
    canvas.create_text(400,200,text="MR FAIRPOINT GOT LOST!!! DON`T GO OUT OF BOUNDS!! TRY AGAIN!",fill="white",font=("",17))  
    canvas.create_text(600,300,text='????(･д･`;) "Wait...where am I?! Hello?"',fill="white",font=("",20))
    window.unbind("<KeyPress>")

def win(): #display win screen when Mr.Squiggles meets Ms. Squiggles
    canvas.create_rectangle(0,0,1024,1024,fill="#660033")
    canvas.create_text(600,200,text="YOU WIN!!! THEY BOTH GOT OUT SAFELY!",fill="white",font=("",20))  #restart the program to try again
    canvas.create_text(450,300,text='(◍•ᴗ•◍)❤ "I FOUND YOU!"    "LET`S ESCAPE TOGETHER!!!" ❤(ㆁᴗㆁ✿)',fill="white",font=("",20))  #restart the program to try again
    window.unbind("<KeyPress>")
 
def hitthief(): #display game over screen when Mr. Squiggles hits a gangster
    canvas.create_rectangle(0,0,1024,1024,fill="#b22c12")
    canvas.create_text(600,100,text="YOU LOSE!",fill="white",font=("",30))  
    canvas.create_text(380,200,text="MR FAIRPOINT GOT ROBBED BY A GANGSTER!!! TRY AGAIN!",fill="white",font=("",20))  
    canvas.create_text(460,300,text='("งメ`ω´ ﾟ)ง≡) "GIVE ME ALL YOUR MONEY!"  (°ロ°；) "AAAAAH!" ',fill="white",font=("",20))
    window.unbind("<KeyPress>")

def still_loop(): #display game over screen if the player hits a gangster, even if the player is not moving when getting git
    if tx1-30 <= x <= tx1+30 and ty1-30 <= y <= ty1+30: #when variable x or y which shows player coordinates is near enough to the coordinates of the first gangster (tx1,ty1), the if statement will trigger a game over screen
        hitthief()
    if L3tx1-30 <= x <= L3tx1+30 and L3ty1-30 <= y <= L3ty1+30: #same idea as in the top if statement but with different variables according to the different gangsters
        hitthief()
    if L3tx2-30 <= x <= L3tx2+30 and L3ty2-30 <= y <= L3ty2+30: 
        hitthief()
    if L3tx3-30 <= x <= L3tx3+30 and L3ty3-30 <= y <= L3ty3+30: 
        hitthief()
    window.after(10,still_loop) #so that the function continues to run after being called

        
def thiefmove1(): #function to move the gangster
    global tx1,ty1,i1 # so that we can use the variables outside of the function

    canvas.move(thief1,i1,0) #canvas.move is used to move the body parts of the gangsters which is confined in the variable thief1 and teye1 horizontally, notice i1 chnages the x axis since the gangster moves horizontally
    canvas.move(teye1,i1,0) #i1 moves the x coordinate
    

    tx1=tx1+i1 # this shows the coordinate of the gangster and adds it by i1 everytime it moves

    if tx1<=20: #if the coordinates is less than or equal 20, it will move to the opposite direction
        i1=3 #this is done by switching the value of i1 from positive to negative
    if tx1>=1024:
        i1=-8 #turn i8 negative again when the coordinate value is more than or equal to 1024

    window.after(10,thiefmove1) #use window.after so that the function is activated after every 10 milliseconds

def L3thiefmove1(): #similar mechanism is used as in thiefmove1, only the number variables is different since the position of the gangsters in level 3 is different
    global L3tx1,L3ty1,L3horizontalspeed1
    
    canvas.move(L3thief1,L3horizontalspeed1,0) 
    canvas.move(L3teye1,L3horizontalspeed1,0) 
    

    L3tx1=L3tx1+L3horizontalspeed1 

    if L3tx1<=150: 
        L3horizontalspeed1=2 
    if L3tx1>=850:
        L3horizontalspeed1=-4 

    window.after(10,L3thiefmove1)


def L3thiefmove2(): #similar mechanism is used as in thiefmove1, only the number variables is different since the position of the gangsters in level 3 is different
    global L3tx2,L3ty2,L3horizontalspeed2
    
    canvas.move(L3thief2,L3horizontalspeed2,0) 
    canvas.move(L3teye2,L3horizontalspeed2,0) 
    

    L3tx2=L3tx2+L3horizontalspeed2 

    if L3tx2<=150: 
        L3horizontalspeed2=2 
    if L3tx2>=850:
        L3horizontalspeed2=-4 

    window.after(10,L3thiefmove2)

def L3thiefmove3(): #similar mechanism is used as in thiefmove1, however this thief moves vertically
    global L3tx3,L3ty3,L3verticalspeed1
    
    canvas.move(L3thief3,0,L3verticalspeed1) #use canvas.move to move the body parts of the gangster, notice that L3verticalspeed1 changes the y axis since the gangster moves vertically
    canvas.move(L3teye3,0,L3verticalspeed1) 
    

    L3ty3=L3ty3+L3verticalspeed1 

    if L3ty3<=530: 
        L3verticalspeed1=6 
    if L3ty3>=770:
        L3verticalspeed1=-2 

    window.after(10,L3thiefmove3)

#initial state of the player and variables to make it move
x = 40
y = 40
d = 5
n = -5
p = 5

#the canvas
canvas=tkinter.Canvas(window,width=1024,height=1024,bg="#5F9E6B") #set the background color of canvas
canvas.place(x=0,y=0)

#Mr Squiggles character design
FAIRPOINT=canvas.create_rectangle(x-20,y-20,x+20,y+20,fill="white")
face=canvas.create_text(40,36,text=",,>᎑<,,")



#level 1 obstacles, provides the deisgn of the obstacles
L1obs1=canvas.create_rectangle(150,0,272,150,fill="red")
L2obs2=canvas.create_rectangle(400,60,500,206,fill="red")
L3obs3=canvas.create_rectangle(600,0,924,130,fill="red")

#Level 2 obstacles
L2obs1=canvas.create_rectangle(580,220,820,320,fill="red")
L2obs2=canvas.create_rectangle(580,380,820,462,fill="red")
L2obs3=canvas.create_rectangle(400,220,500,320,fill="green")
L2obs4=canvas.create_rectangle(400,380,500,462,fill="green")
L2obs5=canvas.create_rectangle(100,220,300,320,fill="yellow")
L2obs6=canvas.create_rectangle(100,380,300,462,fill="yellow")

#Level 3 obstacles
L3obs1=canvas.create_rectangle(0,610,100,712,fill="black")
L3obs2=canvas.create_rectangle(200,610,300,712,fill="black")
L3obs3=canvas.create_rectangle(400,610,500,712,fill="black")
L3obs4=canvas.create_rectangle(580,610,820,712,fill="black")

#Level border design
Level1 = canvas.create_rectangle(0,206,924,256,fill="blue") 
Level2and3 = canvas.create_rectangle(100,462,1024,512,fill="blue")

#initial state of the first gangster and variables to make it move, as well as the body parts of the gangster
tx1=400
ty1=350
i1=-5

thief1=canvas.create_oval(tx1-20,ty1-20,tx1+20,ty1+20,fill="white")
teye1=canvas.create_text(tx1,ty1,text="メ`ω´",fill="black")

#initial state for level 3 thief 1, as well as the body parts of the gangster
L3tx1= 100
L3ty1= 560
L3horizontalspeed1=7

L3thief1=canvas.create_oval(L3tx1-20,L3ty1-20,L3tx1+20,L3ty1+20,fill="white")
L3teye1=canvas.create_text(L3tx1,L3ty1,text="メ`ω´",fill="black")

#initial state for level 3 thief 2, as well as the body parts of the gangster
L3tx2= 100
L3ty2= 755
L3horizontalspeed2=7

L3thief2=canvas.create_oval(L3tx2-20,L3ty2-20,L3tx2+20,L3ty2+20,fill="white")
L3teye2=canvas.create_text(L3tx2,L3ty2,text="メ`ω´",fill="black")


#initial state for level 3 thief 3, as well as the body parts of the gangster
L3tx3= 350
L3ty3= 600
L3verticalspeed1=6

L3thief3=canvas.create_oval(L3tx3-20,L3ty3-20,L3tx3+20,L3ty3+20,fill="white")
L3teye3=canvas.create_text(L3tx3,L3ty3,text="メ`ω´",fill="black")


#design for Ms. Squiggles
MSFAIRPOINT=canvas.create_rectangle(900,720,970,770,fill="pink")
msface=canvas.create_text(930,750,text="ㆁᴗㆁ✿")

#triggers move() after pressing a key on the keyboard
window.bind("<KeyPress>",move)

#timer for gangster in level 2
window.after(10,thiefmove1) 

#timer for gangsters in level 3
window.after(10,L3thiefmove1) #use window.after so that the function is activated after every 10 milliseconds
window.after(10,L3thiefmove2)
window.after(10,L3thiefmove3)


#constantly run the still_loop() so that the game over screen triggers if the player hits a gangster even while not moving
window.after(10,still_loop)




window.mainloop()


