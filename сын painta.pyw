import tkinter
import os
import tkinter.ttk

class App:
    def __init__(self, width, height):
        self.screen_width = width
        self.screen_height = height
        self.counter= 0 
        self.cur_x = 0
        self.cur_y = 0
        self.current_color = 'black'
        self.current_width = 20

        
    def create_window(self):
        self.window = tkinter.Tk()
        self.window.geometry(f'{self.screen_width}x{self.screen_height}')
        self.window.title('Peter')

        logo_img = tkinter.PhotoImage(file="bin/mascot.png")
        self.window.iconphoto(False, logo_img)
        self.window.resizable(False, False)
        self.window.config(bg='#353535')

    def create_color_box(self):
        self.color_box_img = tkinter.PhotoImage(file='bin/color_section.png')
        color_box = tkinter.Label(master=self.window, image=self.color_box_img, bg='#353535')
        color_box.place(x=0, y=50)


    def change_color(self, event):
        self.current_color = event.widget['bg']

        



    def fill_color_box(self):
        
        for n in range(7):
            color = '#' + os.urandom(3).hex()
            color_spot = tkinter.Label(master=self.window, bg=color, width=4, height=2 )
            color_spot.place(x=24 + 30 * self.counter , y= 80 + 50 * n)
            color_spot.bind('<Button-1>', self.change_color)
        #self.counter = self.counter + 1



    def create_color_random_button(self):
        self.random_button_img = tkinter.PhotoImage(file='bin/mascot_random_small.png')
        self.random_button = tkinter.Button(
                master=self.window,
                image=self.random_button_img,
                command=self.fill_color_box
              )  
        self.random_button.place(x=20, y=470)


    def set_cur_pos(self, event):
        self.cur_x = event.x
        self.cur_y = event.y

    

    def make_art(self, event):
        #random_color='#' + os.urandom(3).hex()
        self.canvas.create_line(
            [self.cur_x, self.cur_y, event.x, event.y],
            width=self.current_width,
            fill=self.current_color,
            capstyle=tkinter.ROUND 
            )
        self.cur_x = event.x
        self.cur_y = event.y
    



    def create_canvas(self):

        self.canvas = tkinter.Canvas(
            master=self.window,
            width=850,
            height=500,
            bg='white'
             )
        self.canvas.place(x=120, y=26)
        self.canvas.bind('<Button-1>', self.set_cur_pos)
        self.canvas.bind('<B1-Motion>', self.make_art)

    def slider_changed(self,event):
        self.current_width = float(event)

    

    def create_width_slider(self):
        self.width_slider = tkinter.ttk.Scale(
            master=self.window,
            command=self.slider_changed,
            from_=0,
            to=100
        )    
        self.width_slider.place(x=140,y=550)
        



    
        
    def run(self):
        self.create_window()
        self.create_color_box()
        self.fill_color_box()
        self.create_color_random_button()
        self.create_canvas()
        self.create_width_slider()

        #optimization
        self.window.mainloop()
        
paint = App(1000, 600)
paint.run()








