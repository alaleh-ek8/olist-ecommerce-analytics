import plotly.express as px
import pydeck as pdk

def plot_monthly_sales(df_monthly):
    df = df_monthly.copy()
    fig = px.line(
        data_frame = df,
        x = 'year_month',
        y = 'total_sales',
        labels = {'year_month': 'month', 'total_sales': 'revenue($)'},
        title = 'Monthly Revenue Trend',
        markers = True
    )

    fig.update_layout(
        template = 'plotly_white',
        title_x = 0.5,
        title_xanchor="center",
        xaxis_tickangle = -45,
        height = 500,
        xaxis = dict(showgrid=False),
        yaxis = dict(gridcolor='#f0fdf4')
    )

    fig.update_traces(
        line = dict(width=3, color='#10b981', shape='spline'),
        marker = dict(size=7, color='#059669', line=dict(width=2, color='white')),
        fill = 'tozeroy',
        fillcolor = 'rgba(16, 185, 129, 0.12)',
        hovertemplate = '<b>%{x}</b><br><b>Revenue : $%{y:,.0f}</b><extra></extra>'
    )
    return fig

def plot_top_categories(df_categories):
    df = df_categories.copy()
    fig = px.bar(
        data_frame = df,
        x = 'total_price',
        y = 'product_category_names',
        labels = {'total_price' : 'Revenue ($)' , 'product_category_names' : 'Category'},
        title = 'Top 10 Product Categories by Revenue',
        orientation='h',
        color = 'total_price',
        color_continuous_scale = 'tealgrn'
    )
    fig.update_layout(
        template = 'plotly_white',
        title_x = 0.5,
        title_xanchor="center",
        height = 500,
        yaxis={'categoryorder': 'total ascending','showgrid': False},
        xaxis=dict(gridcolor='#f0fdf4'),
        coloraxis_showscale = False

    )
    fig.update_traces(
        hovertemplate = '<b>%{y}</b><br><b>Revenue : $%{x:,.0f}</b><extra></extra>'
    )
    return fig

def plot_payment_types(df_payment):
    df = df_payment.copy().sort_values(by = 'number_of_transactions', ascending=False)
    total_value = df['number_of_transactions'].sum()
    positions = ['outside' if (v / total_value) < 0.01 else 'inside' for v in df['number_of_transactions']]
    fig = px.pie(
        data_frame = df,
        names = 'payment_type',
        values = 'number_of_transactions',
        hole = 0.4,
        title = 'Payment Methods Distribution',
        color_discrete_sequence=['#10b981', '#06b6d4', '#8b5cf6', '#f59e0b', '#94a3b8']

    )
    fig.update_layout(
        template = 'plotly_white',
        title_x = 0.5,
        title_xanchor="center",
        height=500
    )
    fig.update_traces(
        sort = False,
        textposition = positions,
        textinfo='percent',
        marker=dict(line=dict(color='#ffffff', width=1)),
        insidetextorientation='radial',
        hovertemplate ='<b>%{label}</b><br><b>Transactions : %{value:,}</b><extra></extra>'
)

    return fig

def plot_quarterly_sales(df_quarterly):
    df = df_quarterly.copy()
    season_names = {
        'Q1': 'Summer (Q1)',
        'Q2': 'Autumn (Q2)',
        'Q3': 'Winter (Q3)',
        'Q4': 'Spring (Q4)'
    }
    df['season_label'] = df['season_name'].map(season_names).fillna(df['season_name'])
    season_colors = {
        'Summer (Q1)': '#f59e0b',
        'Autumn (Q2)': '#f97316',
        'Winter (Q3)': '#06b6d4',
        'Spring (Q4)': '#10b981'
    }
    fig = px.bar(
        data_frame = df,
        x = 'season_label',
        y = 'total_price_sale',
        labels = {'season_label' : 'Season','total_price_sale' : 'Revenue ($)'},
        title = 'Quarterly (Seasonality) Sales Analysis',
        orientation='v',
        color = 'season_label',
        color_discrete_map = season_colors
    )
    order = ['Summer (Q1)', 'Autumn (Q2)', 'Winter (Q3)', 'Spring (Q4)']
    fig.update_layout(
        template = 'plotly_white',
        showlegend = False,
        title_x = 0.5,
        title_xanchor="center",
        height = 500,
        xaxis={'categoryorder': 'array', 'categoryarray': order},
        bargap=0.6
    )
    fig.update_traces(
        texttemplate = '$%{y:,.2s}',
        textposition='outside',
        hovertemplate='<b>%{x}</b><br><b>Revenue: $%{y:,.0f}</b><extra></extra>'
    )
    return fig

def plot_top_cities(df_topcity):
    df = df_topcity.copy()
    df['customer_city'] = df['customer_city'].str.title()
    df['share_label'] = df['sales_percentage'].round(1).astype(str) + '%'
    fig = px.bar(
        data_frame = df,
        x = 'total_payment_value',
        y = 'customer_city',
        labels = {'total_payment_value' : 'Revenue ($)' , 'customer_city' : 'City'},
        title = 'Top 15 Cities by Payment Value',
        orientation = 'h',
        text = 'share_label',
        custom_data=['customer_state','sales_percentage'],
        color = 'total_payment_value',
        color_continuous_scale = 'tealgrn'
    )
    fig.update_layout(
       template = 'plotly_white',
        title_x = 0.5,
        title_xanchor="center",
        height = 600,
        coloraxis_showscale = False,
        yaxis = dict(categoryorder = 'total ascending', showgrid = False, title = None ),
        xaxis = dict(showgrid = True, gridcolor = '#f1f5f9', title = 'Total Revenue ($)')
    )
    fig.update_traces(
        textposition = 'outside',
        cliponaxis = False,
        hovertemplate= '<b>%{y}</b> (%{customdata[0]})<br>'
            '<b>Revenue : $%{x:,.0f}</b><br>'
            '<b>Market Share : %{customdata[1]:.2f}%</b>'
            '<extra></extra>'

    )
    return fig


def plot_top_customers(df_top_customers):
    df = df_top_customers.copy()
    df['customer_label'] = df['customer_unique_id'].str[:8] + '...'

    df['bar_label'] = '$' + (df['total_payment_value'] / 1000).round(1).astype(str) + 'k (' + df[
        'number_of_orders'].astype(str) + ' orders)'

    fig = px.bar(
        data_frame=df,
        x='total_payment_value',
        y='customer_label',
        orientation='h',
        color='total_payment_value',
        color_continuous_scale='tealgrn',
        text='bar_label',
        custom_data=['customer_unique_id', 'number_of_orders', 'avg_order_value'],
        labels={'total_payment_value': 'Revenue ($)', 'customer_label': 'Customer ID'},
        title='Top 15 Customers by Delivered Payment Value and Order Frequency'
    )

    fig.update_coloraxes(showscale=False)

    fig.update_layout(
        template='plotly_white',
        title_x=0.5,
        title_xanchor="center",
        height=600,
        yaxis={'categoryorder': 'total ascending'},
        xaxis=dict(
            showgrid=True,
            gridcolor='#f1f5f9'
        ),
        hoverlabel=dict(
            bgcolor="white",
            bordercolor="#cbd5e1",
            font=dict(
                family="Segoe UI, sans-serif",
                size=12,
                color="#475569"
            )
        )
    )

    fig.update_traces(
        textposition='outside',
        hovertemplate=(
            "<b>Customer: %{customdata[0]}<br>"
            "Revenue: $%{x:,.2f}<br>"
            "Orders: %{customdata[1]}<br>"
            "Avg Value: $%{customdata[2]:,.2f}"
            "<extra></extra>"
        )
    )
    return fig

def brazil_map(df_valid):
    view_state = pdk.ViewState(
        latitude= -14.2350,
        longitude= -51.9253,
        zoom= 2,
        min_zoom= 1,
        max_zoom= 15,
        pitch= 0,
    )
    layer_scatter = pdk.Layer(
        type="ScatterplotLayer",
        data= df_valid,
        get_fill_color=[50, 140, 200, 160],
        get_radius=3000,
        pickable=True,
        radius_scale=1,
        radius_min_pixels =1,
        radius_max_pixels =500,
        get_position=["lng", "lat"]
    )
    pdk_map = pdk.Deck(
        map_style="https://basemaps.cartocdn.com/gl/positron-gl-style/style.json",
        layers=[layer_scatter],
        initial_view_state=view_state,
        tooltip={"text": "City: {geolocation_city}\n State: {geolocation_state}"}
    )

    return pdk_map
