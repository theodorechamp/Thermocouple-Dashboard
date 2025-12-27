from dash import Dash, html, dcc, callback, Input
import plotly.express as px
import pandas as pd

app = Dash()

lightmode_colors = {
    'background': "#FFFFFF",
    'text': '#000000'
}

darkmode_colors = {
    'background': '#111111',
    'text': '#7FDBFF'
}

colors = lightmode_colors

df = pd.DataFrame({
    "Fruit": ["Apples", "Oranges", "Bananas", "Apples", "Oranges", "Bananas"],
    "Amount": [4,3,2,2,4,5],
    "City": ["SF", "SF", "SF", "Montreal", "Montreal", "Montreal"]
})

fig = px.bar(df, x="Fruit", y="Amount", color="City", barmode="group")

fig.update_layout(
    plot_bgcolor=colors['background'],
    paper_bgcolor=colors['background'],
    font_color=colors['text'])

app.layout = html.Div(id='page',style={'backgroundColor': colors['background']}, children=[
    html.H1(children='Hello Dash',
            style={
            'textAlign': 'center',
            'color': colors['text']
        }),
                
    html.Div(children='''
                Dash: A web app made with dash
                ''',
                style={
            'textAlign': 'center',
            'color': colors['text']
        }),

    dcc.RadioItems(options=['Light Mode','Dark Mode'],
                        value='Dark Mode',
                        inline=True,
                        id='controls-and-radio-item',
                        style={'color': colors['text']}),
    dcc.Graph(
        id='example-graph',
        figure=fig
    
    )
])

@callback(
    Input(component_id='controls-and-radio-item', component_property='value')
)
def update_mode(selectedmode):
    if selectedmode == 'Dark Mode':
        colors = darkmode_colors
        print('dark')
    elif selectedmode== 'Light Mode':
        colors = lightmode_colors
        print('light')
    fig.update_layout(
        plot_bgcolor=colors['background'],
        paper_bgcolor=colors['background'],
        font_color=colors['text'])


if __name__ == '__main__':
    app.run(debug=True)