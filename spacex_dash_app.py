# Import required libraries
import pandas as pd
import dash
from dash import html
from dash import dcc
from dash.dependencies import Input, Output
import plotly.express as px

# Read the airline data into pandas dataframe
spacex_df = pd.read_csv("spacex_launch_dash.csv")
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()

# Create a dash application
app = dash.Dash(__name__)

# Create an app layout
app.layout = html.Div(children=[html.H1('SpaceX Launch Records Dashboard',
                                        style={'textAlign': 'center', 'color': '#503D36',
                                               'font-size': 40}),
                                # TASK 1: Add a dropdown list to enable Launch Site selection
                                # The default select value is for ALL sites
                                # dcc.Dropdown(id='site-dropdown',...)
                                dcc.Dropdown(
                                    id='site-dropdown',
                                    options=[
                                        {'label': 'All Sites', 'value': 'ALL'},
                                        {'label': 'CCAFS LC-40', 'value': 'CCAFS LC-40'},
                                        {'label': 'VAFB SLC-4E', 'value': 'VAFB SLC-4E'},
                                        {'label': 'KSC LC-39A', 'value': 'KSC LC-39A'},
                                        {'label': 'CCAFS SLC-40', 'value': 'CCAFS SLC-40'}
                                    ],
                                    value='ALL',
                                    placeholder="Select a Launch Site here",
                                    searchable=True
                                ),
                                html.Br(),

                                # TASK 2: Add a pie chart to show the total successful launches count for all sites
                                # If a specific launch site was selected, show the Success vs. Failed counts for the site
                                html.Div(dcc.Graph(id='success-pie-chart')),
                                html.Br(),

                                html.P("Payload range (Kg):"),
                                # TASK 3: Add a slider to select payload range
                                #dcc.RangeSlider(id='payload-slider',...)
                                dcc.RangeSlider(
                                    id='payload-slider',
                                    min=0,
                                    max=10000,
                                    step=1000,
                                    marks={0: '0', 2500: '2500', 5000: '5000', 7500: '7500', 10000: '10000'},
                                    value=[min_payload, max_payload]
                                ),

                                # TASK 4: Add a scatter chart to show the correlation between payload and launch success
                                html.Div(dcc.Graph(id='success-payload-scatter-chart')),

                                # Compte-rendu et Mémo des Insights (Task 5 / Conclusion)
                                html.Br(),
                                html.Hr(),  # Une ligne horizontale de séparation
                                html.H2("Mémo des Insights (Quiz Validation)", style={'color': '#503D36'}),
    
                                dcc.Markdown('''
                                ### 📊 Réponses validées pour le Lab :
    
                                1. **Site avec le plus grand nombre de succès :** `KSC LC-39A` (Possède la plus grande part du camembert global).
                                2. **Site avec le meilleur taux de réussite :** `KSC LC-39A` (Ratio de ~76.9% de réussites en filtrant sur ce site).
                                3. **Plage de charge utile (Payload) avec le meilleur taux de succès :** Entre **2000 kg et 4000 kg** (Forte concentration de lancements réussis).
                                4. **Plage de charge utile avec le moins bon taux de succès :** Entre **5000 kg et 7000 kg** (Quasiment aucun lancement réussi dans cette tranche).
                                5. **Version du Booster Falcon 9 la plus efficace :** `B5` (100% de réussite sur ce dataset, les points orange sont tous situés sur la ligne class=1).
                                ''')

                                ],)

# TASK 2:
# Add a callback function for `site-dropdown` as input, `success-pie-chart` as output
@app.callback(
    Output(component_id='success-pie-chart', component_property='figure'),
    Input(component_id='site-dropdown', component_property='value')
)
def get_pie_chart(entered_site):
    if entered_site == 'ALL':
        # Si TOUS les sites sont sélectionnés, on prend tout le dataframe
        # values='class' va sommer les réussites (les 1) pour chaque site (names='Launch Site')
        fig = px.pie(
            spacex_df, 
            values='class', 
            names='Launch Site', 
            title='Total Success Launches by Site'
        )
        return fig
    else:
        # Si un site spécifique est sélectionné, on filtre le dataframe
        filtered_df = spacex_df[spacex_df['Launch Site'] == entered_site]
        
        # On regroupe par la colonne 'class' (0 ou 1) pour compter le nombre d'échecs et de réussites
        # On utilise juste la taille (size) pour alimenter le camembert
        df_site = filtered_df.groupby(['class']).size().reset_index(name='counts')
        
        fig = px.pie(
            df_site, 
            values='counts', 
            names='class', 
            title=f'Total Success Launches for site {entered_site}'
        )
        return fig

# TASK 4:
# Add a callback function for `site-dropdown` and `payload-slider` as inputs, `success-payload-scatter-chart` as output
@app.callback(
    Output(component_id='success-payload-scatter-chart', component_property='figure'),
    [Input(component_id='site-dropdown', component_property='value'),
     Input(component_id='payload-slider', component_property='value')]
)
def get_scatter_chart(entered_site, payload_range):
    # On commence par filtrer les données en fonction de la plage de masse choisie sur le slider
    low, high = payload_range
    mask = (spacex_df['Payload Mass (kg)'] >= low) & (spacex_df['Payload Mass (kg)'] <= high)
    filtered_df = spacex_df[mask]
    
    if entered_site == 'ALL':
        # Si TOUS les sites sont sélectionnés
        fig = px.scatter(
            filtered_df,
            x='Payload Mass (kg)',
            y='class',
            color='Booster Version Category',
            title='Correlation between Payload and Success for all Sites'
        )
        return fig
    else:
        # Si un site spécifique est sélectionné, on applique un second filtre
        site_filtered_df = filtered_df[filtered_df['Launch Site'] == entered_site]
        fig = px.scatter(
            site_filtered_df,
            x='Payload Mass (kg)',
            y='class',
            color='Booster Version Category',
            title=f'Correlation between Payload and Success for site {entered_site}'
        )
        return fig


# Run the app
if __name__ == '__main__':
    app.run()
