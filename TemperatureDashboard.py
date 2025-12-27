from dash import Dash, html, dcc, callback, Input, Output
import plotly.express as px
import pandas as pd
import numpy as np
from abc import ABC, abstractmethod
from datetime import datetime


class ThermocoupleInterface(ABC):
    num_TCs = 0
    nReads  = 0
    connected = False

    def __init__(self,num_thermocouples):
        self.num_TCs = num_thermocouples

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def readvalues(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass
    
    def setnumberofthermocouples(self,num_thermocouples):
        self.num_TCs = num_thermocouples

class ThermocoupleInterface_Simulated(ThermocoupleInterface):
    def connect(self):
        print('Connected to simulated Thermocouple device')
        self.connected = True
        return True
    
    def readvalues(self):
        nReads = nReads + 1
        if nReads > 30000:
            nReads = 0
        
        tc_values = []
        for i in range(0,self.num_TCs):
            tc_values.append(np.sin(i + nReads))
        time = datetime.now().time()
        values = dict(time=time,tc_values=tc_values)
        return values
    
    def disconnect(self):
        print('Disconnected from simulated Thermocouple device')
        self.connected = True
        return True

#config info
lightmode_colors = {
    'background': "#FFFFFF",
    'text': '#000000'
}
darkmode_colors = {
    'background': '#111111',
    'text': '#7FDBFF'
}

#Eventually this df will have to be defined in config file and have values
#read from rs485
df = pd.read_csv('testdata.csv')
Thermocouple_Names = df.columns.tolist()[1:]
plot = px.line()

app = Dash()


app.layout = [
    html.Div(className='headerelement', children='The Golden Kegg',
                style={'textAlign':'center','fontSize':30}),
    html.Hr(),
    html.Div(className='ThermocoupleSelector', children=[
        html.Label('Plotted Thermocouples'),
        dcc.Checklist(Thermocouple_Names,Thermocouple_Names[0:1],inline=True,id='tcselector')
    ]),
    html.Div(className='Plot',children=[
        dcc.Graph(id='mainplot')
    ]),
    dcc.Checklist(['Connect?'],id='connect_checkbox'),
    dcc.RadioItems(['TC Watchdog'],id='tcwatchdog'),
    dcc.Interval(id="poll-thermocouples",
                interval=2000,
                n_intervals=-1)
]


@callback(
    Output(component_id='mainplot', component_property='figure'),
    Input(component_id='tcselector', component_property='value')
)
def update_plotted_tcs(selectedtcs):
    #print(selectedtcs)
    df2 = df[selectedtcs]
    plot = px.line(df,x='Time', y=selectedtcs, 
    title='Temperature vs Time', markers=True
    )
    plot.update_layout(yaxis=dict(title=dict(text='Temperature (F)')),
                       legend=dict(title=dict(text='Thermocouples')))
    return plot

@callback(
    Output(component_id='tcwatchdog', component_property='value'),
    Input(component_id='tcwatchdog', component_property='value'),
    Input(component_id='poll-thermocouples', component_property='n_intervals')
)
def poll_tcs(tcwatchdog_value,n_intervals):
    #df = df
    #print(tcwatchdog_value)
    if tcwatchdog_value == '':
        return 'TC Watchdog'
    else:
        return ''

##this needs serious expansion, RS485 open connection, handle timeout etc.
@callback(
    Output(component_id='poll-thermocouples', component_property='disabled'),
    Input(component_id='connect_checkbox', component_property='value')
)
def init_connection(connection_selection):
    if not connection_selection:
        return True
    else:
        return False

if __name__ == '__main__':
    app.run(debug=True)
