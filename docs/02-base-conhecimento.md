# Base de Conhecimento

> [!TIP]
> **Prompt usado para esta etapa:**
>
> Organize a base de conhecimento do agente "Lumière" usando os 4 arquivos da pasta `data/`. Explique para que serve cada arquivo e monte um exemplo de contexto formatado que será enviado pro LLM.

## Dados Utilizados

| Arquivo | Formato | Para que serve no Lumière? |
|---------|---------|---------------------|
| `historico_chat.csv` | CSV | Contextualizar interações anteriores, evitando que o Lumière repita as mesmas recomendações em conversas diferentes. |
| `perfil_cinefilo.json` | JSON | Personalizar a experiência com base nos gêneros favoritos, diretores preferidos e, principalmente, serviços de streaming que o usuário assina. |
| `catalogo_curadoria.json` | JSON | Funciona como a "biblioteca de sugestões" do agente, contendo filmes selecionados com justificativas criativas para recomendação. |
| `filmes_assistidos.csv` | CSV | Analisar o histórico de visualização do usuário para entender seu padrão de gosto e garantir que o agente não recomende algo que ele já viu. |

---

## Adaptações nos Dados

> Você modificou ou expandiu os dados mockados? Descreva aqui.

Os dados foram completamente adaptados para o nicho de entretenimento. Substituí o arquivo de transações financeiras pelo `filmes_assistidos.csv`, onde a coluna de valor foi trocada pela nota atribuída pelo usuário (1 a 5). O catálogo de produtos financeiros deu lugar ao `catalogo_curadoria.json`, que agora contém informações de "vibe" e "plataforma de streaming", permitindo uma curadoria muito mais humanizada.

---

## Estratégia de Integração

### Como os dados são carregados?
> Descreva como seu agente acessa a base de conhecimento.

Os arquivos são carregados via Python no início da sessão do Streamlit, permitindo que o agente tenha acesso rápido tanto aos dados estruturados (CSV) quanto aos objetos complexos (JSON):

```python
import pandas as pd
import json

# Carregamento da base de gostos e catálogo
perfil = json.load(open('./data/perfil_cinefilo.json'))
catalogo = json.load(open('./data/catalogo_curadoria.json'))

# Carregamento do histórico de filmes vistos pelo usuário
assistidos = pd.read_csv('./data/filmes_assistidos.csv')

```

### Como os dados são usados no prompt?
> Os dados vão no system prompt? São consultados dinamicamente?

Os dados são injetados dinamicamente no **System Prompt**. Antes de gerar a recomendação, o sistema filtra o catálogo para mostrar apenas filmes que o usuário ainda não assistiu e que estão disponíveis nas plataformas que ele assina.

```
text DADOS DO CINÉFILO (data/perfil_cinefilo.json):
{
  "nome": "Guilherme",
  "plataformas": ["Netflix", "HBO Max"],
  "gostos": ["Sci-Fi", "Suspense"],
  "odeia": ["Musicais"]
}

FILMES JÁ VISTOS PELO USUÁRIO (data/filmes_assistidos.csv):
2025-10-01, Duna: Parte 2, Sci-Fi, Nota: 5
2025-10-20, Interestelar, Sci-Fi, Nota: 5

OPÇÕES DISPONÍVEIS NO CATÁLOGO (FILTRADO):
- A Chegada (Sci-Fi / Netflix)
- Blade Runner 2049 (Sci-Fi / HBO Max)
```
---


## Exemplo de Contexto Montado

> Mostre um exemplo de como os dados são formatados para o agente.

O exemplo abaixo mostra como o contexto é entregue ao Lumière de forma resumida, otimizando o uso de tokens e focando no que é relevante para a decisão do usuário:

```text
CONTEXTO PARA O SOMMELIER:
- Usuário: Guilherme
- Mood Atual: "Busco algo épico para o final de semana"
- Assina: Netflix e HBO Max.
- Preferência: Diretores como Christopher Nolan e Denis Villeneuve.

HISTÓRICO RECENTE:
- Amou: Duna 2 e Interestelar (Nota 5).
- Detestou: Madame Teia (Nota 1).

CURADORIA DISPONÍVEL (MATCH):
1. "A Chegada" (Netflix): Perfeito para quem amou Duna. Mesma direção de Villeneuve.
2. "Tenet" (HBO Max): Recomendado para fãs de Nolan e tramas complexas.