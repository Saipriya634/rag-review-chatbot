\# AI Review RAG Chatbot



!\[App Screenshot](screenshot.png)



A Streamlit-based Retrieval-Augmented Generation chatbot that answers questions about customer reviews.



\## Features



\- Semantic search using Sentence Transformers

\- Cosine similarity-based review retrieval

\- Local LLM response generation using Ollama and Llama 3.2

\- Streamlit web interface

\- Displays source reviews used for each answer



\## Tech Stack



\- Python

\- Streamlit

\- Pandas

\- Sentence Transformers

\- Scikit-learn

\- Ollama

\- Llama 3.2



\## How to Run



\### 1. Clone the repository



```bash

git clone https://github.com/Saipriya634/rag-review-chatbot.git

cd rag-review-chatbot

```



\### 2. Install dependencies



```bash

pip install -r requirements.txt

```



\### 3. Install Ollama



Download and install Ollama from:



https://ollama.com/download



\### 4. Pull the Llama 3.2 model



```bash

ollama pull llama3.2

```



\### 5. Start Ollama



```bash

ollama run llama3.2

```



\### 6. Run the Streamlit application



Open another terminal and run:



```bash

streamlit run app.py

```



The application will open automatically in your browser.



\## Example Questions



\* How was the delivery?

\* Was the product tasty?

\* What complaints did customers mention?

\* How was the pasta quality?

\* Was the packaging good?



\## Project Workflow



1\. User enters a question.

2\. The question is converted into an embedding using Sentence Transformers.

3\. Cosine similarity retrieves the most relevant customer reviews.

4\. The retrieved reviews are passed as context to Ollama (Llama 3.2).

5\. The model generates an answer based only on the retrieved reviews.

6\. The chatbot displays both the generated answer and the supporting reviews.



\## Author



\*\*Saipriya\*\*



GitHub: https://github.com/Saipriya634



