from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.tabbedpanel import TabbedPanel

Builder.load_string("""
<Tabbedlayout>:
    TabbedPanel:
        do_default_tab: False
        TabbedPanelItem:
            text: 'Tab 1'
            BoxLayout:
                orientation: 'vertical'
                Label:
                    text: 'Content of Tab 1'
        TabbedPanelItem:
            text: 'Tab 2'
            BoxLayout:
                orientation: 'vertical'
                Label:
                    text: 'Content of Tab 2'
""")

class Tabbedlayout(BoxLayout):
    pass
class MyApp(App):
    def build(self):
        return Tabbedlayout()
    
def run_kivy_app():
    app = MyApp()
    app.run()

run_kivy_app()
