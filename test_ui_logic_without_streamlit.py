"""Headless Streamlit API stub used for import/render path smoke testing only.
Does not replace an actual Windows browser test.
"""
import sys, types, runpy
from pathlib import Path
project=Path(__file__).resolve().parent
sys.path.insert(0,str(project))
class Context:
    def __enter__(self):return self
    def __exit__(self,*a):return False
class UI(types.ModuleType):
    def __init__(self):
        super().__init__('streamlit')
        self.session_state={}
    def set_page_config(self,*a,**k):pass
    def markdown(self,*a,**k):pass
    def caption(self,*a,**k):pass
    def write(self,*a,**k):pass
    def progress(self,*a,**k):pass
    def image(self,*a,**k):pass
    def error(self,*a,**k):pass
    def warning(self,*a,**k):pass
    def dataframe(self,*a,**k):pass
    def plotly_chart(self,*a,**k):pass
    def button(self,*a,**k):return False
    def columns(self,cols,*a,**k):return [Context() for _ in range(cols if isinstance(cols,int) else len(cols))]
    def popover(self,*a,**k):return Context()
    def expander(self,*a,**k):return Context()
    def spinner(self,*a,**k):return Context()
    def text_input(self,*a,**k):return ''
    def segmented_control(self,*a,**k):return self.session_state.get('site_page','Overview')
    def radio(self,label,options,*a,**k):return options[0]
    def cache_resource(self,*a,**k):return lambda f:f
    def cache_data(self,*a,**k):return lambda f:f
u=UI();sys.modules['streamlit']=u
for page in ['Overview','Try the AI','Research Findings','Support & About','Prediction Result']:
    u.session_state.clear()
    u.session_state.update({'site_page':'Try the AI' if page=='Prediction Result' else page,
        'show_result':page=='Prediction Result'})
    runpy.run_path(str(project/'app.py'),run_name='__main__')
    print('PASS:',page)
print('PASS: All five view paths executed headlessly. This is not a browser launch.')
