import streamlit as st
# import matplotlib.pyplot as plt
import plotly.express as px
import pandas as pd
# import time
import base64
from streamlit_theme import st_theme
from typing import cast

st.set_page_config(layout="wide")

theme: dict = cast(dict, st_theme())

with open('static/darktable_exported/mohammed-kara-tnkb5EcWN9I-unsplash.jpg', 'rb') as img_file:
    st.html(f"""
    <style>
        .stApp {{
            background-image: url('data:image/jpeg; base64,{base64.b64encode(img_file.read()).decode()}');
            background-repeat: no-repeat;
            background-attachment: fixed;
            /* background-position: center; */
            background-size: cover;
        }}
    </style>
    """)

hide_header_style = """
    <style>
    [data-testid="stHeader"] {background-color: rgba(0,0,0,0)}
    </style>
"""
st.markdown(hide_header_style, unsafe_allow_html=True)   

st.html("""
    <style>
    .block-container {
        padding-top: 0rem;
        padding-bottom: 0rem;
    }
    </style>
""")

st.markdown("""
    <style>
    img {
        image-rendering: -webkit-optimize-contrast; /* Chrome/Safari */
        image-rendering: crisp-edges; /* Firefox */
        max-width: 100%;
        height: auto;
    }
    </style>
""", unsafe_allow_html=True)   

# st.image('static/CV.jpg', width=200,
#          output_format='PNG'
#          )

st.html("""
<style>
    body {
        background-image: url("../static/darktable_exported/mohammed-kara-tnkb5EcWN9I-unsplash.jpg");
        background-repeat: no-repeat;
        background-attachment: fixed;
        background-size: cover;
        font-size: 1em;
        font-family: "Geomini", Verdana, Geneva, Tahoma, sans-serif;
        margin-left: 4em;
        margin-top: 3em;
    }
    h1 {
        font-size: 4em;
        margin-block: 0;
    }
    .centered_div {
        position: absolute;
        top: 50dvh;
        transform: translate(0, -50%);
    }
    #hero {
        font-size: 3em;
        font-weight: 700;
        line-height: 1.2;
        text-shadow: 0 0.2em 2em rgba(210, 105, 30, 0.5);
        animation: myAnim 1s ease-in;
    }

    @keyframes myAnim {
        from{opacity: 0; transform: translateY(0.6rem);}
        to{opacity: 100;}
    }
    
    .glass-card {
        background: rgba(255, 255, 255, 0.0);
        backdrop-filter: blur(25px);
        -webkit-backdrop-filter: blur(18px);
        border: 1px solid rgba(255,255,255,0.15);
        border-radius: 1.2em;
        box-shadow: 0 0.4em 1.6em rgba(0,0,0,0.15);
        font-size: 0.8em;
        line-height: 1.2;
        position: relative;
        transition: .35s ease;

        width: fit-content;
        padding: 1em  2em;
    }

    .glass-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 20px 60px rgba(0,0,0,.18);
    }

    #about-me {
        margin-bottom: 5rem;
        margin-top: 2em;
        /* font-size: 1em; */
        text-align: center;
        font-weight: 700;
        cursor: pointer;
        position: absolute;
        top: 70dvh;
    }
    
    #about-me:hover {
        box-shadow: 0 20px 60px #cd863f79;
    }

    @media (orientation: portrait) {
        body {
            margin-left: 2em;
            font-size: 2.5dvw;
        }
        #about-me {
            font-size: 1.5em;
        }
    }

    a {
        color: white;
        text-decoration: none;
    }
</style>""")

st.html("""
<div>
    <h1>Marco Bianchi</h1>
    <p class="glass-card"><span style='color: darkgray; font-weight: bold;'>Applied Data Scientist</span><br><span style="color: aqua;">Machine Learning ⋅ Physics ⋅ AI Engineering</span></p>
</div>
<div class="centered_div">
    <h1 id='hero'>From CERN to AI:<br>intelligent solutions<br>powered by data</h1>
</div>
<a class="glass-card" id="about-me" href="flow">Explore</a>
""")

###########################

# "# Marco Bianchi"
# st.markdown(":gray[**Applied Data Scientist**]<br>:orange[Machine Learning $\\cdot$ Physics $\\cdot$ AI Engineering]", unsafe_allow_html=True)


# st.html(f"""
# <style>
#     .centered_header {{
#         text-align: center !important;
#         color: #7c3bed;
#         font-size: clamp(2rem, 5vw, 4rem);
#         animation: myAnim;
#         animation-duration: 1s;
#         animation-timing-function: ease-in;
#     }}
#     .centered_header div {{
#         text-align: center !important;
#     }}

#     @keyframes myAnim{{
#     from{{opacity: 0; transform: translateY(0.5rem)}}
#     to{{opacity: 100;}}
#     }}
    
#     #hero {{
#         /*text-align: center;*/
#         color: {theme['primaryColor']};
#         font-size: clamp(2rem, 5vw, 3rem);
#         font-weight: 700;
#         line-height: 1.2;
#         animation: myAnim 1.5s ease;
#     }}

#     .glass-card {{
#         background: rgba(255, 255, 255, 0.0);
#         backdrop-filter: blur(25px);
#         -webkit-backdrop-filter: blur(18px);
#         border: 1px solid rgba(255,255,255,0.15);
#         border-radius: 24px;
#         box-shadow: 0 8px 32px rgba(0,0,0,0.15);
#         text-align: center;
#         font-size: clamp(1rem, 5vw, 1.5rem);
#         line-height: 1.2;
#         position: relative;
#         display: inline-block;
#         transition: .35s ease;
#         margin-top: 5rem;
#         margin-bottom: 5rem;
#     }}

#     .glass-card:hover {{
#         transform: translateY(-4px);
#         box-shadow: 0 20px 60px rgba(0,0,0,0.18)
#     }}

#     .menu, .menu-item {{
#         width: 10rem;
#         padding: 1rem;
#         border-radius: 24px;
#         border: 0;
#         background-color: transparent;
#         display: flex;
#         align-items: center;
#         justify-content: center;
#         transition: all 0.2s ease;
#     }}

#     .menu:hover{{
#         box-shadow: 0 20px 60px rgba(205, 134, 63, 0.5)
#     }}

#     .menu-overlay {{
#         position: absolute;
#         top: 50%;
#         left: 50%;
#         transform: translate(-50%, -50%);
#         z-index: 100;
#         pointer-events: none;
#     }}

#     .menu-ring{{
#         position: relative;
#         width: 13rem;
#         height: 13rem;
#         transform: scale(0);
#         opacity: 0;
#         transition:
#             transform 0.4s cubic-bezier(0.34, 1.56, 0.64, 1),
#             opacity 0.2s ease;
#     }}

#     .menu-ring.open{{
#         transform: scale(1);
#         opacity: 1;
#         pointer-events: auto;
#     }}


# /* Menu items arranged in a circle */
#     .menu-item {{
#     --angle: calc(var(--i) * (360deg / var(--total)) - 90deg);
#     --radius: 4rem;

#     background: var(--st-background-color);
#     position: absolute;
#     top: 50%;
#     left: 50%;
#     margin: -1.6125rem;
#     transform: rotate(var(--angle)) translate(var(--radius))
#         rotate(calc(-1 * var(--angle)));
#     }}

#     .menu-item:hover {{
#     transform: rotate(var(--angle)) translate(var(--radius))
#         rotate(calc(-1 * var(--angle))) scale(1.15);
#     border-color: var(--st-primary-color);
#     background: var(--st-secondary-background-color);
#     }}

#     .menu-item.selected {{
#     border-color: var(--st-primary-color);
#     background: var(--st-secondary-background-color);
#     }}

#     /* Backdrop when menu is open (must be outside .menu-overlay to avoid
#     its transform creating a containing block for position: fixed) */
#     .menu-backdrop {{
#     display: none;
#     position: fixed;
#     inset: 0;
#     background: var(--st-background-color);
#     opacity: 0;
#     transition: opacity 0.3s ease;
#     z-index: 99;
#     }}

#     .menu-backdrop.open {{
#     display: block;
#     opacity: 0.7;
#     }}

#     /* Center decoration */
#     .menu-ring::after {{
#     content: "";
#     position: absolute;
#     top: 50%;
#     left: 50%;
#     width: 2rem;
#     height: 2rem;
#     transform: translate(-50%, -50%);
#     border-radius: 50%;
#     background: var(--st-secondary-background-color);
#     border: 2px dashed var(--st-border-color);
#     opacity: 0.6;
#     box-sizing: border-box;
#     }}

# </style>
# """)

# st.html(f"""
# <div style='height: 5dvh'>  </div>
# <h1 id='hero'>From CERN to AI:<br>Intelligent solutions powered by data</h1>
# """)

# st.html(f"""
# <div class='glass-card'>
#     <button class='menu'><span class='selector-text'>Explore</span></button>

#     <div class="menu-backdrop" id="backdrop"></div>

#     <div class="menu-overlay" id="overlay">
#         <div class="menu-ring" id="ring">
#             <!-- Items generated dynamically from data.options -->
#         </div>
#     </div>
# </div>
# """)

####################################

# with open("static/CV.pdf", 'rb') as cv:
#     st.download_button(
#         label=":primary[Get my CV]",
#         data=cv.read(),
#         file_name="marco_bianchi_CV.pdf",
#         mime='application/octet-stream'
#     )

# with st.expander(":primary[**My Curriculum Vitae**]", 
#                 #  width=770,
#                 type='compact'
#                 ):
#     st.pdf("static/CV.pdf")

# st.header("Featured Projects")

# tab1, tab2 = st.tabs([
#     "ALICE Experiment -- CERN",
#     "Turin Traffic Lights",
#     # "Curriculum Vitae"
#     ])

# with tab1:
#     # st.markdown("### 🧪 CERN – ALICE Experiment")
#     st.markdown("""## ALICE -- CERN\n### Anisotropic Flow of $^3$He nuclei in Pb-Pb collisions\nExtracting collective behavior from petabyte-scale particle collision data
#                 """)
#     # st.write("Large-scale experimental data analysis & ML")

#     m1, m2, m3 = st.columns(3)

#     kpi = [1.1, 155.2, 6]
#     np1 = m1.empty()
#     np2 = m2.empty()
#     np3 = m3.empty()

#     # for i in range(10):
#     np1.markdown(f"## :primary[${kpi[0]:.1f}$ PB]\n**Raw experimental data**")
#         # time.sleep(0.2)
#     np2.markdown(f"## :primary[${kpi[1]:.1f}$ GB]\n**Physics-selected data**")
#     np3.markdown(f"## :primary[$O(10^{kpi[2]:.0f})$]\n**Collision events analyzed**")
#     ## Plot v3 e v4 con centralità e pT selezionabile

#     centrality_options = ["0-20%", "20-40%", "40-60%"]
#     selected_centralities = []

    
#     df3 = pd.read_csv('static/out_v3.csv')
#     df4 = pd.read_csv('static/out_v4.csv')

#     df3.loc[df3["cent"].str.contains('0_20'), "cent"] = centrality_options[0]
#     df3.loc[df3["cent"].str.contains('20_40'), "cent"] = centrality_options[1]
#     df3.loc[df3["cent"].str.contains('40_60'), "cent"] = centrality_options[2]

#     df4.loc[df4["cent"].str.contains('0_20'), "cent"] = centrality_options[0]
#     df4.loc[df4["cent"].str.contains('20_40'), "cent"] = centrality_options[1]
#     df4.loc[df4["cent"].str.contains('40_60'), "cent"] = centrality_options[2]

#     with st.container(border=True):
#         st.caption("Select centrality")
#         cols = st.columns(len(centrality_options))
#         for col, cent in zip(cols, centrality_options):
#             with col:
#                 if st.checkbox(cent, value=True):
#                     selected_centralities.append(cent)

#         filtered_df3 = df3[df3['cent'].isin(selected_centralities)]
#         filtered_df4 = df4[df4['cent'].isin(selected_centralities)]
#         COLOR_MAP = {
#         "0-20%": "#E69F00",
#         "20-40%": "#56B4E9",
#         "40-60%": "#009E73",
#         }
#         col1, col2 = st.columns(2)

#         with col1:
#             fig_v3 = px.scatter(
#                 filtered_df3,
#                 x="xlow",
#                 y="value",
#                 error_y="error",
#                 color="cent",
#                 title=r"v₃ vs pₜ",
#                 labels={"xlow": r"pₜ", "value": r"v₃"},
#                 color_discrete_map=COLOR_MAP
#             )
#             fig_v3.update_layout(legend_title_text="Centrality")
#             st.plotly_chart(fig_v3, width="stretch", theme="streamlit")

#         with col2:
#             fig_v4 = px.scatter(
#                 filtered_df4,
#                 x="xlow",
#                 y="value",
#                 error_y="error",
#                 color="cent",
#                 title=r"v₄ vs pₜ",
#                 labels={"xlow": r"pₜ", "value": r"v₄"},
#                 color_discrete_map=COLOR_MAP,
                
#             )
#             fig_v4.update_layout(legend_title_text="Centrality")
#             st.plotly_chart(fig_v4, width="stretch")


#     st.subheader("Tech Stack")
#     cols = st.columns([3, 4, 3.5, 5.5], width=400, gap="xxsmall")
#     cols[0].button(":primary[C++]")
#     cols[1].button(":primary[Python]")
#     cols[2].button(":primary[ROOT]")
#     cols[3].button(":primary[Pandas]")

# def get_lat_lon(geom):
#     while not geom[0].isdecimal:
#         geom = geom[1:]
#     return [float(x) for x in geom.strip(")").split()]


# with tab2:
#     # st.markdown("### 🚦 Urban Traffic Modeling")
#     st.markdown("### Agent-based Traffic Light Network")
#     st.write("Simulation-driven data science for smart mobility")
#     m = st.columns(3)
#     m[0].markdown("## :primary[$15k+$ agents]\n**Multi-agent AI apporoach**")
#     m[0].markdown("## :primary[$+30\\%$]\n**Average vehicle speed**")
#     m[1].markdown("## :primary[$10k+$]\n**FIPA messages per hour**") # how many messages per hour?
#     m[1].markdown("## :primary[$-43\\%$]\n**Stopped vehicles**") # how many messages per hour?
#     m[2].markdown("## :primary[$3734$]\n**Simulated traffic lights**")
#     m[2].markdown("## :primary[$-15\\%$]\n**Mean absolute acceleration\\***")
#     st.caption("\\* Mean absolute acceleration was used as a proxy for vehicle emissions")
#     import geopandas as gpd

#     gdf = gpd.read_file("static/junctions_fium5.shp", encoding="utf-8")
#     with st.container(border=True):
#         st.map(
#             gdf.get_coordinates(), 
#             latitude='y', 
#             longitude='x', 
#             size=1, 
#             color=theme["primaryColor"], 
#             zoom=12.5,
#             # width=900
#             )
    
#     st.subheader("Tech Stack")
#     cols = st.columns([3, 2.8, 3.5, 5.5], width=400, gap="xxsmall")
#     cols[0].button(":primary[Gama]")
#     cols[1].button(":primary[QGIS]")
#     cols[2].button(":primary[Python]", key="pippo")
    
# st.divider()
# st.space()
# st.subheader("Get in touch")
# col1, col2, col3 = st.columns([5, 5.65, 10], width=350, gap="xxsmall")

# col1.link_button("GitHub", "https://github.com/marcobianchi463", type="primary")
# col2.link_button("LinkedIn", "https://linkedin.com/in/marco-bianchi-373327327", type="primary")
# col3.link_button("Email", "mailto:marco.bianchi411@gmail.com", type="primary")

# """

# """

# # footer="""<style>
# # a:link , a:visited{
# # color: blue;
# # background-color: transparent;
# # text-decoration: underline;
# # }

# # a:hover,  a:active {
# # color: red;
# # background-color: transparent;
# # text-decoration: underline;
# # }

# # .footer {
# # position: fixed;
# # left: 0;
# # bottom: 0;
# # width: 100%;
# # background-color: white;
# # color: black;
# # text-align: center;
# # }
# # </style>
# # <div class="footer">
# # <p>Developed with ❤ by </p>
# # </div>
# # """
# # st.markdown(footer,unsafe_allow_html=True)