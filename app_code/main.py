from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.graphics import RoundedRectangle, Color,Rectangle
from kivy.uix.textinput import TextInput
from plyer import filechooser
from kivy.uix.image import Image
from kivy.metrics import dp



class myapp(App):
    def build(self):
        self.root=BoxLayout(orientation="vertical")
        self.posts=[]
        self.page=ScrollView(size_hint=(1,1),do_scroll_x=False,do_scroll_y=True)
        self.header=BoxLayout(orientation="horizontal",size_hint_y=None,padding=dp(10),pos_hint={"x": 0, "top": 0.1}
,height=100)
        with self.header.canvas.before:
            Color(0.1,0.3,0.7,1)
            self.header.bg=Rectangle(pos=self.header.pos,size=self.header.size)
        self.header.bind(pos=self.header_update,size=self.header_update)
        self.header.add_widget(Label(text="New Page"))
        self.body=BoxLayout(orientation="vertical",size_hint_y=None,padding=dp(20))
        with self.body.canvas.before:
            Color(1,1,1,1)
            self.body.bg=RoundedRectangle(size=self.body.size,pos=self.body.pos,radius=[10])
        self.body.bind(pos=self.update,size=self.update,minimum_height=self.body.setter("height"))
        self.entry_form=BoxLayout(orientation="horizontal",size_hint=(1,None),spacing=dp(15),height=50,pos_hint={"top":1},padding=dp(10))
        self.entry_form.add_widget(Label(text="Message: ",size_hint_x=None,width=100))
        self.message=TextInput(multiline=False,size_hint_x=None,width=300,hint_text="im willing to start next year....",hint_text_color=(1,0.4,0.8,0.7))
        self.submit=Button(text="post",background_normal="",background_color=(0.1,0.5,0.4,1),size_hint_x=None,width=70)
        self.submit.bind(on_release=self.post_message)
        self.browse=Button(text="Browse image",background_normal="",background_color=(0.1,0.5,0.4,1),size_hint_x=None,width=120)
        self.browse.bind(on_release=self.browse_image)
        
        self.entry_form.add_widget(self.message)
        self.entry_form.add_widget(self.browse)
        self.entry_form.add_widget(self.submit)
        
        self.root.add_widget(self.entry_form)
        
        self.root.add_widget(self.header)
        self.page.add_widget(self.body)
        self.root.add_widget(self.page)
        return self.root
    def browse_image(self,*args):
        filechooser.open_file(title="What do you want to post",filters=[("Image files","*.png","*.jpg","*.jpeg")],on_selection=self.select_handle)
    def select_handle(self,selection):
        if selection:
            self.path=selection[0]
            
            
    def post_message(self,*args):
        info=self.message.text
        self.posts.append([info,self.path])
        self.body.clear_widgets()
        
        for item in self.posts:
            info=item[0]
            path=item[1]
            card=BoxLayout(orientation="vertical",size_hint=[1,None],height=200,padding=dp(5))
            card.add_widget(Label(text=info,color=(0.1,0.5,0.4,1),size_hint_y=None,height=50))
            img=Image(source=path,size_hint_y=None,height=100,allow_stretch=False,keep_ratio=True)
            card.add_widget(img)
            self.body.add_widget(card)
        self.page.scroll_y=0   
        
    def header_update(self,*args):
        self.header.bg.pos=self.header.pos
        self.header.bg.size=self.header.size
        
    def update(self,*args):
        self.body.bg.size=self.body.size
        self.body.bg.pos=self.body.pos
    
    
if __name__ == "__main__":
    myapp().run()
    
