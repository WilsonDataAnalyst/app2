from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.graphics import RoundedRectangle, Color,Rectangle


class myapp(App):
    def build(self):
        self.root=BoxLayout(orientation="vertical")
        self.page=ScrollView(size_hint=(1,1))
        self.header=BoxLayout(orientation="horizontal",size_hint_y=None,pos_hint={"x": 0, "top": 0.1}
,height=100)
        with self.header.canvas.before:
            Color(0.1,0.3,0.7,1)
            self.header.bg=Rectangle(pos=self.header.pos,size=self.header.size)
        self.header.bind(pos=self.header_update,size=self.header_update)
        self.header.add_widget(Label(text="New Page"))
        self.body=BoxLayout(orientation="vertical")
        with self.body.canvas.before:
            Color(1,1,1,1)
            self.body.bg=RoundedRectangle(size=self.body.size,pos=self.body.pos,radius=[10])
        self.body.bind(pos=self.update,size=self.update,minimum_height=self.body.setter("height"))
        self.root.add_widget(self.header)
        self.page.add_widget(self.body)
        self.root.add_widget(self.page)
        return self.root
    def header_update(self,*args):
        self.header.bg.pos=self.header.pos
        self.header.bg.size=self.header.size
        
    def update(self,*args):
        self.body.bg.size=self.body.size
        self.body.bg.pos=self.body.pos
    
    
if __name__ == "__main__":
    myapp().run()
    
