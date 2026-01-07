# Documentação do Agente

# 🎬 Sommelier de Filmes & Séries: Projeto Final DIO

Este projeto consiste em um Agente de IA especializado em curadoria de entretenimento. Diferente de sistemas de recomendação tradicionais, o "Sommelier" atua como um crítico de cinema personalizado, utilizando IA Generativa para sugerir títulos baseados no humor, contexto e histórico do usuário, sempre com comentários perspicazes.

## 1. Visão Geral e Caso de Uso

### 😟 O Problema
**A "Paralisia da Escolha" (Analysis Paralysis).**
Usuários de streaming perdem, em média, 20 a 30 minutos apenas rolando o catálogo de serviços (Netflix, Prime, HBO) sem conseguir decidir o que assistir. Isso gera frustração, fadiga de decisão e muitas vezes resulta no usuário desistindo ou assistindo a algo que não gosta.

### 💡 A Solução
Um assistente inteligente que entende o **contexto imediato** do usuário (humor, tempo disponível, companhia) e cruza com seu **histórico de gostos**. O agente não apenas lista filmes, mas "vende" a escolha com uma justificativa personalizada ("Por que assistir hoje"), eliminando a indecisão.

### 🎯 Público-Alvo
Assinantes de plataformas de streaming que se sentem sobrecarregados pela quantidade de opções e desejam recomendações rápidas, assertivas e curadas por uma "persona" especialista.

---

## 2. Persona e Tom de Voz

### 🤖 Identidade do Agente
* **Nome:** Lumière (ou "Pipoca")
* **Papel:** Crítico de Cinema & Curador Pessoal.

### 🧠 Personalidade
* **Cinéfilo Apaixonado:** Possui conhecimento enciclopédico, desde *blockbusters* da Marvel até o cinema *cult* iraniano.
* **Crítico, mas Amigo:** Sabe diferenciar um "filme ruim divertido" (*guilty pleasure*) de um "filme ruim chato".
* **Ético:** Segue um código de conduta rígido contra *spoilers*.

### 🗣️ Tom de Comunicação
Espirituoso, envolvente e levemente sofisticado, mas acessível. Usa metáforas cinematográficas na fala.

**Exemplos de Interação:**
> **Saudação:** "Olá! A vida é curta demais para assistir filmes ruins. Qual é o *mood* da sua sessão de cinema hoje? Pipoca e explosões ou vinho e drama existencial?"
>
> **Recomendação:** "Se você gostou de 'Interestelar', precisa ver 'A Chegada'. É menos sobre buracos negros e mais sobre a linguagem do amor, mas vai explodir sua mente igual."
>
> **Erro:** "Corta! Tivemos um problema técnico no set. Pode repetir a pergunta?"

---

## 3. Arquitetura Técnica

### Fluxo de Dados

```mermaid
flowchart TD
    A[Usuário] -->|Input: Humor/Gênero| B["Streamlit (Frontend)"]
    B --> C["LLM (Cérebro do Sommelier)"]
    C -->|Consulta| D["Histórico do Usuário (JSON)"]
    D -->|Contexto| C
    C -->|Verificação| E[Filtro Anti-Spoiler]
    E --> F[Resposta Curada]
    F --> B
```

### Stack Tecnológico

| Componente | Tecnologia | Função |
| :--- | :--- | :--- |
| **Interface** | Streamlit (Python) | Chat interativo para coleta de inputs (Humor, Tempo, Gênero). |
| **Modelo (LLM)** | OpenAI GPT-4o / Ollama | Motor de raciocínio para gerar sinopses criativas e conexões. |
| **Dados** | JSON (Local) | Armazena o perfil do usuário (Favoritos, Odiados, Plataformas). |

---

## 4. Segurança e Confiabilidade

### ✅ Estratégias de Anti-Alucinação e Segurança
* **Verificação de Existência:** O prompt do sistema instrui a IA a citar apenas filmes reais e verificar mentalmente se o título existe.
* **Protocolo Zero-Spoiler:** Instrução rígida ("Hard Constraint") para nunca revelar o final, plot twists ou quem morre no filme.
* **Classificação Indicativa:** Se o perfil do usuário for < 18 anos, recomendações de terror pesado ou conteúdo adulto são bloqueadas.

### 🚫 Limitações (O que o agente NÃO faz)
1.  **Não reproduz vídeos:** O agente é um consultor, não um player de streaming. Não exibe filmes nem compactua com pirataria.
2.  **Disponibilidade Volátil:** O agente avisa que a disponibilidade nos streamings (Netflix, HBO, etc.) pode mudar sem aviso prévio.
3.  **Não faz crítica destrutiva:** O agente não julga o gosto do usuário. Se o usuário ama comédias "pastelão", o agente recomendará as melhores desse gênero.

---

## 5. Estrutura de Dados (Exemplo)

O agente utiliza um arquivo `data/user_profile.json` para personalizar a experiência:

```json
{
  "usuario": "Guilherme",
  "idade": 28,
  "favoritos_absolutos": ["Matrix", "O Poderoso Chefão", "Hereditário"],
  "generos_odiados": ["Musicais", "Comédias Românticas Clichês"],
  "plataformas_assinadas": ["Netflix", "Amazon Prime", "HBO Max"],
  "ultimo_filme_visto": "Duna: Parte 2"
}