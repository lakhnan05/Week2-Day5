# Week 2 - Day 5: LangChain and OpenAI Practice

This project contains Python examples for calling an OpenAI chat model through LangChain. It demonstrates prompt templates, streaming responses, LCEL chains, text output parsing, and in-memory chat history.

## Project files

- `breakfastIdea.py` - asks the model for five healthy breakfast ideas and streams the response.
- `practice/basicGenAI.py` - demonstrates prompt formatting and streaming a recipe response.
- `practice/basicGenAIWithHistory.py` - interactive recipe chat with in-memory session history.
- `requirements.txt` - Python packages used by the examples.

## Setup

From the project directory:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root:

```text
OPENAI_API_KEY=your_api_key_here
```

Do not commit your `.env` file or API key to Git.

## Run the examples

Generate breakfast ideas:

```powershell
python breakfastIdea.py
```

Run the basic recipe example:

```powershell
python practice/basicGenAI.py
```

Run the interactive chat-with-history example:

```powershell
python practice/basicGenAIWithHistory.py
```

Type `exit` or `quit` in the interactive program to stop.

## Key concepts

- `ChatPromptTemplate` defines the messages sent to the model.
- `ChatOpenAI` creates the LangChain model interface.
- `|` combines prompt, model, and output parser components in an LCEL chain.
- `stream()` prints response chunks as they arrive.
- `StrOutputParser()` converts the model response to text.
- `RunnableWithMessageHistory` and `InMemoryChatMessageHistory` preserve messages for an interactive session in memory. Stored history lasts only as long as the Python process.