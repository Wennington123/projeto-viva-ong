# filepath: gerar_tabela_concorrentes.py
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Dados dos concorrentes
concorrentes = [
    ["Plataforma", "Tipo", "Preço", "Destaque", "Pontos Fortes", "Pontos Fracos"],
    ["Google Classroom", "Gratuito", "Grátis", "Integração Google", "Gratuito, fácil uso, integração Docs", "Limitado para gestão"],
    ["Moodle", "Open Source", "Gratuito*", "Personalização", "Muito flexível, plugins, gratuito", "Curva alta, precisa servidor"],
    ["Microsoft Teams", "Freemium", "Grátis*", "Teams Educação", "Teams + Office, reuniões", "Complexo, depende 365"],
    ["SGE - Sistema de Gestão", "Pago", "R$ 500+/mês", "Gestão completa", "Notas, frequência, relatórios", "Caro, interface antiga"],
    ["Knewin", "Pago", "Sob consulta", "Portal do aluno", "Completo, brasileiro", "Preço elevado"],
    ["Água Viva (Proposta)", "Web App", "A definir", "Chatbot + Diário", "Especializado, chatbot, código matrícula", "A desenvolver"]
]

# Cores
header_color = '#00ACC1'
row_colors = ['#ffffff', '#f5fafa', '#ffffff', '#f5fafa', '#ffffff', '#f5fafa', '#e0f7fa']

# Criar figura
fig, ax = plt.subplots(figsize=(16, 8))
ax.axis('off')

# Título
fig.suptitle('📊 Análise de Concorrentes - Sistema de Gestão Educacional', 
             fontsize=18, fontweight='bold', color='#006064', y=0.98)

# Criar tabela
table = ax.table(
    cellText=concorrentes[1:],
    colLabels=concorrentes[0],
    cellLoc='center',
    loc='center',
    colWidths=[0.12, 0.10, 0.10, 0.15, 0.26, 0.27]
)

# Estilizar tabela
table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1.2, 2)

# Colorir cabeçalho
for i in range(len(concorrentes[0])):
    table[(0, i)].set_facecolor(header_color)
    table[(0, i)].set_text_props(color='white', fontweight='bold')

# Colorir linhas
for i in range(1, len(concorrentes)):
    for j in range(len(concorrentes[0])):
        table[(i, j)].set_facecolor(row_colors[i])
        if i == len(concorrentes) - 1:  # Última linha (proposta)
            table[(i, j)].set_text_props(fontweight='bold')
            table[(i, j)].set_edgecolor('#00ACC1')
            table[(i, j)].set_linewidth(2)

# Adicionar nota
fig.text(0.5, 0.02, '*Preços podem variar. Custo pode incluir hospedagem, manutenção e suporte.', 
         ha='center', fontsize=9, style='italic', color='#666')

plt.tight_layout()
plt.savefig('tabela_concorrentes.png', dpi=150, bbox_inches='tight', 
            facecolor='white', edgecolor='none')
plt.close()

print("✅ Tabela gerada: tabela_concorrentes.png")