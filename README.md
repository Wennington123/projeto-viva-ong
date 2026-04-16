# 💧 Projeto VIVA - Instituto Água Viva

> **Conectando Família e Educação através da Tecnologia**

## 📋 Sobre o Projeto

O **Projeto VIVA** é uma plataforma web para comunicação estruturada entre o **Instituto Água Viva** (ONG em Petrolina-PE) e as famílias atendidas. A solução visa melhorar o acompanhamento pedagógico e aumentar o engajamento das famílias através de uma interface simples e acessível, com integração via WhatsApp.

## 🎯 Problema

A comunicação com pais/responsáveis ocorre de forma informal (mensagens isoladas ou recados pelas crianças), comprometendo:
- Acompanhamento pedagógico
- Participação das famílias
- Monitoramento do progresso individual

## 💡 Solução

Plataforma web (webview app) com:
- **Módulo Administrador (ONG)**: Dashboard com métricas, envio de comunicados, gestão de famílias
- **Módulo Família**: Visualizar progresso da criança, receber comunicados, responder à ONG

## 🚀 Funcionalidades Principais

### 1. Comunicados Estruturados
- Relatórios de progresso, convites para eventos, alertas de frequência
- Envio em massa ou segmentado
- Registro histórico de envios

### 2. Acompanhamento de Engajamento
- Indicadores de famílias ativas e taxa de retorno
- Alertas automáticos para famílias de baixo engajamento
- Dashboard com métricas em tempo real

### 3. Integração WhatsApp
- Envio de comunicados via WhatsApp
- Respostas direcionadas ao sistema
- Compatibilidade com dispositivo móvel

### 4. Acessibilidade
- Interface simples para baixa familiaridade tecnológica
- Design responsivo (mobile-first)
- Baixo custo de implementação

## 📁 Estrutura do Projeto

```
VivAProject/
├── prototipo.html              # Protótipo interativo do sistema
├── pitch.md                    # Documento de apresentação do projeto
├── workflow.txt                # Fluxo de trabalho do sistema
├── gerar_tabela_concorrentes.py # Script para gerar análise competitiva
├── tabela_concorrentes.png     # Análise de concorrentes (imagem)
├── workflow.png                # Diagrama do fluxo (imagem)
├── logo_viva.jpeg              # Logo do Instituto Água Viva
├── .gitignore                  # Arquivos ignorados pelo Git
└── README.md                   # Este arquivo
```

## 🛠️ Como Executar o Protótipo

1. Clone este repositório:
```bash
git clone https://github.com/SEU_USUARIO/viva-agua-viva.git
cd viva-agua-viva
```

2. Abra o arquivo `prototipo.html` em qualquer navegador:
```bash
# No Windows
start prototipo.html

# No Mac
open prototipo.html

# No Linux
xdg-open prototipo.html
```

3. **Login para teste**:
   - **Administrador**: Digite `admin` no campo de email
   - **Família**: Digite qualquer outro nome (ex: `joao`)

## 📊 Análise de Concorrentes

Para gerar a tabela comparativa de concorrentes:

```bash
python gerar_tabela_concorrentes.py
```

Isso criará o arquivo `tabela_concorrentes.png` com a análise competitiva.

## 🌍 Alinhamento com ODS (Objetivos de Desenvolvimento Sustentável)

| ODS | Objetivo |
|-----|----------|
| **ODS 4** | Educação de Qualidade - Melhorar acompanhamento pedagógico |
| **ODS 10** | Redução das Desigualdades - Acessibilidade a famílias vulneráveis |
| **ODS 16** | Instituições Eficazes - Comunicação estruturada e documentada |

## 📱 Stack Tecnológico (Proposto)

- **Frontend**: HTML5, CSS3, JavaScript
- **Backend**: API REST (Node.js ou Python)
- **Banco de Dados**: PostgreSQL ou SQLite
- **Integração**: WhatsApp API (Twilio ou similar)
- **Hospedagem**: Cloud de baixo custo (Vercel/Render/Heroku)

## 👥 Público-Alvo

- **Primário**: ~150 famílias com diferentes níveis de escolaridade
- **Secundário**: Equipe pedagógica, educadores, coordenadores, voluntários

## 📈 Métricas Esperadas

| Indicador | Meta |
|-----------|------|
| Famílias atendidas | ~150 |
| Aumento no engajamento | até **30%** |
| Redução de papel | **100%** (digital) |
| Taxa de resposta | > **70%** |

## 🔄 Próximos Passos

- [x] Protótipo interativo criado
- [x] Estudo de concorrentes
- [ ] Definir stack tecnológica
- [ ] Desenvolver MVP (Mínimo Viável)
- [ ] Testar com famílias selecionadas
- [ ] Implementar integração WhatsApp
- [ ] Medir engajamento e ajustar

## 🤝 Contribuindo

Este é um projeto social do Instituto Água Viva. Para contribuir ou saber mais, entre em contato.

## 📄 Licença

Projeto desenvolvido para fins sociais e educacionais.

---

**Instituto Água Viva** - Petrolina-PE 💧

*"Conectando Família e Educação"*