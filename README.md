# Weather Dispatcher - API + Streamlit 

![Status](https://img.shields.io/badge/Status-Concluído-green?style=flat-Color=white)

Uma aplicação interativa desenvolvida em Python com **Streamlit** que consome a [WeatherAPI](https://www.weatherapi.com/) para fornecer dados meteorológicos como temperatura atual, previsões, alertas críticos em tempo real e fuso horário.

## Funcionalidades

- **🌡️ Temperatura Atual:** Exibe o clima em tempo real com métricas de sensação térmica.
- **📅 Previsão Futura:** Consulta condições climáticas para datas específicas.
- **⚠️ Alertas:** Monitora avisos governamentais de eventos climáticos extremos.
- **🕰️ Fuso Horário:** Mostra a hora local exata da cidade pesquisada.

## Tecnologias Utilizadas

- **Python**: Linguagem principal.
- **Streamlit**: Interface web interativa.
- **Requests**: Consumo da API REST.
- **Python-dotenv**: Gerenciamento de variáveis de ambiente (segurança de chaves).
- **DateTime**: Manipulação de dados e formatos de hora.

## 📦 Como Instalar e Rodar

### 1. Clonar o repositório
```bash
git clone [https://github.com/fernandaaraujo0202/web_API-Streamlit-meteorologia.git](https://github.com/fernandaaraujo0202/web_API-Streamlit-meteorologia.git)

cd web_API-Streamlit-meteorologia

cd src
```

### 2. Configure o ambiente virtual

```
python -m venv venv
# No Windows:
venv\Scripts\activate
# No Linux/Mac:
source venv/bin/activate
```
### 3. Instalar as dependências

```
uv sync

#ou

pip install -r requirements.txt

```

### 4. Configurar sua API KEY

Crie um arquivo ```.env``` na raiz do projeto e adicione sua chave da WeatherAPI conforme exemplificado no arquivo ```.env-example```

### 5. Execute

```
streamlit run main.py
```