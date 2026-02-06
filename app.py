import streamlit as st
import pandas as pd
import copy
import plotly.express as px
import requests


@st.cache_data
def get_data(data_path):
    df = pd.read_csv(data_path)
    
    return df

@st.cache_data
def get_values(col):
    return sorted(st.session_state["df"][col].unique())
    

def update_df():
    st.session_state["df_fil"]= st.session_state["df"][
        (st.session_state["df"]["league"].isin(st.session_state["league"])) &
        (st.session_state["df"]["club"].isin(st.session_state["club"])) &
        (st.session_state["df"]["player_position"].isin(st.session_state["player_position"])) &
        (st.session_state["df"]["Injury"].isin(st.session_state["Injury"])) &
        (st.session_state["df"]["player_name"].isin(st.session_state["player_name"])) &
        ((st.session_state["df"]["player_age"] >= st.session_state["player_age"][0]) & (st.session_state["df"]["player_age"] <= st.session_state["player_age"][1])) &
        ((st.session_state["df"]["Games missed"] >= st.session_state["Games missed"][0]) & (st.session_state["df"]["Games missed"] <= st.session_state["Games missed"][1])) &
        ((st.session_state["df"]["Season"] >= st.session_state["Season"][0]) & (st.session_state["df"]["Season"] <= st.session_state["Season"][1])) 
        ]

st.set_page_config(
    page_title="ANÁLISIS DE LESIONES 2020-2025",
    page_icon = "⚽",
    layout= "wide",
    initial_sidebar_state="expanded",
)

if "df" not in st.session_state:
    st.session_state["df"] = pd.DataFrame()

if "df_filter" not in st.session_state:
    st.session_state["df_fil"] = pd.DataFrame()


data_path = './full_dataset_thesis - 1.csv'


st.session_state["df"]= get_data(data_path)




def generate_plot(var1, var2, var3, color_var, num_var, plot_type):

    if plot_type == "Bar":
        fig = px.bar(
            st.session_state["df_fil"],
            x = var1,
            y = num_var,
            color = color_var,
            ) 
        
    elif plot_type == "Pie":
    
        fig = px.pie(
                st.session_state["df_fil"],
                values = num_var,
                names = var1,
                )
                
    elif plot_type == "Scatter":
    
        fig = px.scatter(
                st.session_state["df_fil"],
                x = var1,
                y = var2,
                size = num_var,
                color=color_var,
                )
                
    elif plot_type == "Heatmap":
    
        fig = px.density_heatmap(
                st.session_state["df_fil"],
                x = var1,
                y = var2,
                z = num_var,
                text_auto=True,
                )
                
    elif plot_type == "Treemap":
    
        fig = px.treemap(
                st.session_state["df_fil"],
                path = [var1, var2, var3],
                values = num_var,
                color = color_var,
                )
                
    return fig    

     


def page_1():

    st.title("European Football Injuries (2020-2025)")
    st.subheader("About Dataset")
    with st.container(height=400):
        st.markdown(open("./description_analytics.html").read(), unsafe_allow_html=True)

    with st.expander("Dataframe"):
        st.write(st.session_state["df"])
    
    with st.expander("Describe"):
        st.write(st.session_state["df"].describe())

def page_2():

    if st.session_state["df_fil"].empty:
        st.session_state["df_fil"] = copy.copy(st.session_state["df"])
        

    st.subheader("⚽ Data Analytics")

    col_plot_1, col_plot_2 = st.columns([5,1])

    with col_plot_1:
        fig_plot = st.empty()

    with col_plot_2:
        plot_type = st.selectbox(

            "Type of plot",
            options= ["Bar", "Pie", "Heatmap", "Scatter","Treemap"],

        )
        var1 = st.selectbox(
            "1st variable",
            options= st.session_state["df_fil"].columns,
        )

        var2 = st.selectbox(
            "2nd variable",
            options=st.session_state["df_fil"].columns,
        )

        var3 = st.selectbox(
            "3rd variable",
            options=st.session_state["df_fil"].columns,
        )
        num_var= st.selectbox(
            "Numeric variable",
            options=["player_age", "Games missed", "Season"],
        )
        color_var = st.selectbox(
            "Color variable",
            options=st.session_state["df_fil"].columns,
        )

    with st.expander("Filters"):

        with st.form("filter_form"):
            col_categories, col_numeric = st.columns([1,1])
            with col_categories:
                league_values = get_values("league")
                sel_league = st.multiselect(
                    "League",
                    options= league_values,
                    help= "League",
                    default=league_values,
                    key="league",
                )
                club_values = get_values("club")
                sel_club = st.multiselect(
                    "Club",
                    options= club_values,
                    help= "Club",
                    default= club_values,
                    key="club",
                )
                position_values = get_values("player_position")
                sel_position = st.multiselect(
                    "Position",
                    options= position_values,
                    help= "Position",
                    default= position_values,
                    key="player_position",
                )
                injury_values = get_values("Injury")
                sel_injury = st.multiselect(
                    "Injury",
                    options= injury_values,
                    help= "Injury",
                    default= injury_values,
                    key="Injury",
                )
                name_values = get_values("player_name")
                sel_name = st.multiselect(
                    "Player",
                    options= name_values,
                    help= "Player",
                    default= name_values,
                    key="player_name",
                )

            with col_numeric:
                age_values = get_values("player_age")
                sel_age = st.slider(
                    "Age",
                    min_value=int(st.session_state["df"]["player_age"].min()), 
                    max_value=int(st.session_state["df"]["player_age"].max()), 
                    value=(int(st.session_state["df"]["player_age"].min()), int(st.session_state["df"]["player_age"].max())),
                    key = "player_age",
                )
                games_missed_values = get_values("Games missed")
                sel_age = st.slider(
                    "Games missed",
                    min_value=int(st.session_state["df"]["Games missed"].min()), 
                    max_value=int(st.session_state["df"]["Games missed"].max()), 
                    value=(int(st.session_state["df"]["Games missed"].min()), int(st.session_state["df"]["Games missed"].max())),
                    key = "Games missed",
                )
                season_values = get_values("Season")
                sel_season = st.select_slider(
                    "Season",
                    options=season_values, 
                    value=(season_values[0], season_values[-1]),
                    key = "Season",
                )

                submit = st.form_submit_button("Update")

        if submit:
            update_df()
        
        
        st.write(st.session_state["df_fil"])

    fig = generate_plot(var1, var2, var3, color_var, num_var, plot_type)
    fig_plot.write(fig)
        



   
        




    

    
st.sidebar.title("Navegación")
seleccion = st.sidebar.radio("Ir a:", ["Dataset description", "Interactive Analytics"])

if seleccion == "Dataset description":
    page_1()
else:
    page_2()