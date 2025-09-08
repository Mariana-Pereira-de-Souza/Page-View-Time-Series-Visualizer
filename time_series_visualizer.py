import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Importar dados e definir índice
df = pd.read_csv("fcc-forum-pageviews.csv", parse_dates=["date"], index_col="date")

# Limpar dados: remover 2,5% superiores e 2,5% inferiores
df = df[(df["value"] >= df["value"].quantile(0.025)) &
        (df["value"] <= df["value"].quantile(0.975))]

# Função para gráfico de linhas
def draw_line_plot():
    fig, ax = plt.subplots(figsize=(12,6))
    ax.plot(df.index, df["value"], color='red')
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")
    plt.xticks(rotation=45)
    plt.tight_layout()
    fig.savefig("line_plot.png")
    return fig

# Função para gráfico de barras
def draw_bar_plot():
    df_bar = df.copy()
    df_bar['Year'] = df_bar.index.year
    df_bar['Month'] = df_bar.index.month_name()
    
    df_grouped = df_bar.groupby(['Year', 'Month'])['value'].mean().unstack()
    
    # Ordenar os meses corretamente
    month_order = ['January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    df_grouped = df_grouped[month_order]
    
    fig = df_grouped.plot(kind='bar', figsize=(12,8)).figure
    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")
    plt.tight_layout()
    fig.savefig("bar_plot.png")
    return fig

# Função para gráficos de caixa
def draw_box_plot():
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['Year'] = df_box['date'].dt.year
    df_box['Month'] = df_box['date'].dt.strftime('%b')  # Nome abreviado do mês
    df_box['Month_Num'] = df_box['date'].dt.month
    df_box = df_box.sort_values('Month_Num')

    # Garantir que os valores são float para evitar erro do NumPy
    df_box['value'] = df_box['value'].astype(float)
    
    fig, axes = plt.subplots(1, 2, figsize=(15,6))
    
    sns.boxplot(x='Year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')
    
    sns.boxplot(x='Month', y='value', data=df_box, ax=axes[1])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')
    
    plt.tight_layout()
    fig.savefig("box_plot.png")
    return fig
