# from tkinter import *
# from tkinter import ttk
#
# root = Tk()
# root.title("METANIT.COM")
# root.geometry("250x200")
#
# # создаем набор вкладок
# notebook = ttk.Notebook()
# notebook.pack(expand=True, fill=BOTH)
#
# # создаем пару фреймвов
# frame1 = ttk.Frame(notebook)
# frame2 = ttk.Frame(notebook)
#
# frame1.pack(fill=BOTH, expand=True)
# frame2.pack(fill=BOTH, expand=True)
#
# # добавляем фреймы в качестве вкладок
# notebook.add(frame1, text="Python")
# notebook.add(frame2, text="Java")
#
# root.mainloop()

# import tkinter as tk
# from tkinter import ttk
#
# class windows(tk.Tk):
#     def __init__(self, *args, **kwargs):
#         tk.Tk.__init__(self, *args, **kwargs)
#         # Adding a title to the window
#         self.wm_title("Test Application")
#
#         # creating a frame and assigning it to container
#         container = tk.Frame(self, height=400, width=600)
#         # specifying the region where the frame is packed in root
#         container.pack(side="top", fill="both", expand=True)
#
#         # configuring the location of the container using grid
#         container.grid_rowconfigure(0, weight=1)
#         container.grid_columnconfigure(0, weight=1)
#
#         # We will now create a dictionary of frames
#         self.frames = {}
#         # we'll create the frames themselves later but let's add the components to the dictionary.
#         for F in (MainPage, SidePage, CompletionScreen):
#             frame = F(container, self)
#
#             # the windows class acts as the root window for the frames.
#             self.frames[F] = frame
#             frame.grid(row=0, column=0, sticky="nsew")
#
#         # Using a method to switch frames
#         self.show_frame(MainPage)
#
#         def show_frame(self, cont):
#             frame = self.frames[cont]
#             # raises the current frame to the top
#             frame.tkraise()
#
#         class MainPage(tk.Frame):
#             def __init__(self, parent, controller):
#                 tk.Frame.__init__(self, parent)
#                 label = tk.Label(self, text="Main Page")
#                 label.pack(padx=10, pady=10)
#
#                 # We use the switch_window_button in order to call the show_frame() method as a lambda function
#                 switch_window_button = tk.Button(
#                     self,
#                     text="Go to the Side Page",
#                     command=lambda: controller.show_frame(SidePage),
#                 )
#                 switch_window_button.pack(side="bottom", fill=tk.X)
#
#         class SidePage(tk.Frame):
#             def __init__(self, parent, controller):
#                 tk.Frame.__init__(self, parent)
#                 label = tk.Label(self, text="This is the Side Page")
#                 label.pack(padx=10, pady=10)
#
#                 switch_window_button = tk.Button(
#                     self,
#                     text="Go to the Completion Screen",
#                     command=lambda: controller.show_frame(CompletionScreen),
#                 )
#                 switch_window_button.pack(side="bottom", fill=tk.X)
#
#         class CompletionScreen(tk.Frame):
#             def __init__(self, parent, controller):
#                 tk.Frame.__init__(self, parent)
#                 label = tk.Label(self, text="Completion Screen, we did it!")
#                 label.pack(padx=10, pady=10)
#                 switch_window_button = ttk.Button(
#                     self, text="Return to menu", command=lambda: controller.show_frame(MainPage)
#                 )
#                 switch_window_button.pack(side="bottom", fill=tk.X)
#                 if __name__ == "__main__":
#                     testObj = windows()
#                     testObj.mainloop()

from tkinter import *
from tkinter import ttk

class Notebook:

    def __init__(self,title):
        self.root = Tk()
        self.root.title(title)
        self.notebook = ttk.Notebook(self.root)

    def add_tab(self,title,text):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame,text=title)
        label = ttk.Label(frame,text=text)
        label.grid(column=1,row=1)
        self.notebook.pack()

    def run(self):
        self.root.mainloop()

nb = Notebook('Example')
nb.add_tab('Frame One','This is on Frame One')
nb.add_tab('Frame Two','This is on Frame Two')
nb.run()