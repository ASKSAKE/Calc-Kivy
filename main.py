from kivy.app import App

from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.boxlayout import BoxLayout

from kivy.config import Config

width = 360
height = 540

Config.set('graphics', 'resizable', '0')
Config.set('graphics', 'width', width)
Config.set('graphics', 'height', height)

class Calc(App):
    def build(self):
        self.formula = ''
        bl = BoxLayout(orientation='vertical', padding=15)
        gl = GridLayout(cols = 3, spacing=3)
        
        self.lbl = Label(text='0', font_size = 38, halign='right', valign="center", size_hint=[1, .4], text_size=[width+35, height * .4 - 30])
        bl.add_widget(self.lbl)

        gl.add_widget(Button(text='1', on_press=self.add_numba))
        gl.add_widget(Button(text='2', on_press=self.add_numba))
        gl.add_widget(Button(text='3', on_press=self.add_numba))

        gl.add_widget(Button(text='4', on_press=self.add_numba))
        gl.add_widget(Button(text='5', on_press=self.add_numba))
        gl.add_widget(Button(text='6', on_press=self.add_numba))

        gl.add_widget(Button(text='7', on_press=self.add_numba))
        gl.add_widget(Button(text='8', on_press=self.add_numba))
        gl.add_widget(Button(text='9', on_press=self.add_numba))

        gl.add_widget(Button(text='+', on_press=self.operator))
        gl.add_widget(Button(text='0', on_press=self.add_numba))
        gl.add_widget(Button(text='=', on_press=self.equal))

        bl.add_widget(gl)

        return bl
    
    def triada(self, num):
        spisok = []
        num = num.replace(" ", "")
        for i, digit in enumerate(reversed(num)):
            spisok.append(digit)

            if (i+1) % 3 == 0 and i != len(num)-1:
                spisok.append(' ')
            result = "".join(reversed(spisok))
        return result

    def add_numba(self, instance):
        self.formula += str(instance.text)
        self.formula = self.triada(self.formula)
        self.lbl.text = self.formula
            
    def operator(self, instance):
        self.formula += str(instance.text)
        self.lbl.text = self.formula

    def equal(self, instance):
        self.formula = str(eval(self.lbl.text.replace(" ", '')))
        self.lbl.text = self.triada(self.formula)
        self.formula = ''

# THis is just change for testing git log
if __name__ == "__main__":
    Calc().run()