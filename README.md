# 🧠 Algebra Insight
### An Explainable AI System for Algebraic Misconception Detection

<p align="center">
  <strong>Understand the mistake, not just the answer.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/AI-Agentic%20RAG-purple" />
  <img src="https://img.shields.io/badge/Math-SymPy-green" />
  <img src="https://img.shields.io/badge/Team-3%20Members-orange" />
</p>

---

## 📌 Overview

Algebra Insight is an AI-powered educational prototype designed to identify and explain students' algebraic misconceptions by analyzing their individual problem-solving steps.

Traditional mathematical evaluation often focuses on the final answer. However, two students can arrive at the same incorrect answer through completely different mathematical mistakes.

Algebra Insight addresses this problem by examining intermediate calculations, detecting the first incorrect transformation, verifying mathematical correctness, and providing explanations and targeted practice.

**Our goal is to move beyond answer checking towards understanding how students think.**

---

## 🚨 Problem Statement

Consider the equation:

`2(x + 3) = 14`

Two students solve it differently.

**Student A – Distributive Property Error**

```text
2(x + 3) = 14
2x + 3 = 14
2x = 11
x = 5.5
```

**Student B – Inverse Operation Error**

```text
2(x + 3) = 14
2x + 6 = 14
2x = 11
x = 5.5
```

Both students arrive at the same incorrect answer: `x = 5.5`.

However, their first mistakes are different.

| Student | First Incorrect Step | Detected Misconception |
|---|---|---|
| Student A | 2x + 3 = 14 | Distributive property error |
| Student B | 2x = 11 | Incorrect inverse operation |

Algebra Insight identifies these differences instead of treating both students as having the same problem.

---

## ✨ Key Features

### 1. Step-by-Step Algebra Analysis
- Accepts algebraic equations and student working.
- Examines mathematical transformations.
- Identifies the first incorrect step.
- Provides the mathematically correct transformation.

### 2. Misconception Detection
- Identifies potential algebraic misconceptions.
- Differentiates between errors that produce the same final answer.
- Provides a likely explanation for the detected mistake.

### 3. Mathematical Verification
- Uses SymPy for symbolic mathematical operations.
- Checks mathematical equivalence.
- Verifies final answers against the original equation.

### 4. AI-Powered Explanations
- Uses an AI agent to generate contextual explanations.
- Uses retrieval-augmented generation (RAG) to retrieve relevant mathematical knowledge.
- Helps students understand why their approach was incorrect.

### 5. Knowledge Base Retrieval
- Retrieves relevant algebra concepts.
- Uses mathematical fundamentals, worked examples, and common misconceptions.
- Provides supporting educational context.

### 6. Targeted Practice
- Generates practice questions based on identified misconceptions.
- Encourages students to improve their understanding through additional exercises.

---

## 🏗️ System Architecture

Algebra Insight combines deterministic mathematical verification with an AI-powered retrieval and explanation pipeline.

```text
          STUDENT INPUT
                |
                v
       Equation + Working
                |
                v
       ALGEBRA ANALYSIS
                |
                v
       SymPy Verification
                |
                v
      First Error Detection
                |
                v
       Misconception Analysis
                |
                v
         AI AGENT (LLM)
                |
                v
       RAG KNOWLEDGE RETRIEVAL
                |
                v
       Contextual Explanation
                |
                v
       Targeted Practice
                |
                v
        STREAMLIT DASHBOARD
```

### Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive user interface |
| SymPy | Symbolic mathematical verification |
| LangChain | AI agent and tool orchestration |
| ChromaDB | Vector database |
| Hugging Face Embeddings | Text embeddings |
| OpenRouter | LLM API access |
| DuckDuckGo Search | External information retrieval |

---

## 📂 Project Structure

```text
Algebra-Insight/
│
├── app/
│   ├── agents/
│   ├── loaders/
│   ├── prompts/
│   ├── rag/
│   ├── retrieval/
│   ├── vectorstore/
│   ├── utils/
│   ├── config.py
│   └── main.py
│
├── data/
│   └── documents/
│
├── ingest.py
├── run.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- pip
- OpenRouter API key

### 1. Clone the Repository

```bash
git clone https://github.com/Mani-king/Algebra-Insight.git
cd Algebra-Insight
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```powershell
venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### 5. Build the Knowledge Base

```bash
python ingest.py
```

This processes the available educational documents, generates embeddings, and stores them in ChromaDB.

### 6. Launch the Application

```bash
python -m streamlit run app/main.py
```

Open:

`http://localhost:8501`

---

## 🔬 How It Works

**Step 1 – Input:** The student enters an algebraic equation and their individual solution steps.

**Step 2 – Analysis:** The system parses the equation and examines the transformations using mathematical verification.

**Step 3 – Error Detection:** The system identifies the first mathematically incorrect transformation.

**Step 4 – Misconception Identification:** It associates the detected error with a likely mathematical misconception.

**Step 5 – AI Explanation:** The AI agent retrieves relevant knowledge and generates a contextual explanation.

**Step 6 – Practice:** The student receives additional questions to reinforce the relevant concept.

---

## 🎯 Expected Impact

- Helps identify the reasoning behind incorrect mathematical answers.
- Supports more personalized learning.
- Helps educators understand students' common algebraic difficulties.
- Encourages conceptual understanding rather than answer memorization.
- Provides a foundation for future intelligent tutoring systems.

---

## ⚠️ Current Limitations

Algebra Insight is a prototype and has certain limitations:

- Misconception labels represent likely explanations, not definitive conclusions about a student's thinking.
- Current mathematical analysis focuses on supported algebraic transformations.
- AI-generated explanations may require mathematical verification.
- The knowledge base depends on the quality and coverage of its source documents.
- Further testing with real student responses is required.

---

## 🚀 Future Enhancements

- Expand misconception detection to additional algebra topics.
- Introduce student learning profiles and progress tracking.
- Develop educator dashboards and classroom analytics.
- Improve misconception classification using validated student-response datasets.
- Add multilingual mathematical explanations.
- Evaluate the system with real-world classroom data.

---

## 👥 Project Team

**Algebra Insight is a collaborative project developed by three team members.**

| Team Member | GitHub Profile | Responsibility |
|---|---|---|
| Member 1 | [@Mani-king](https://github.com/Mani-king) | Project architecture, AI integration and RAG |
| Member 2 | [@USERNAME_2](https://github.com/USERNAME_2) | Frontend development and interface |
| Member 3 | [@USERNAME_3](https://github.com/USERNAME_3) | Mathematical verification, testing and documentation |

*Replace the placeholder usernames and responsibilities with the actual team details.*

---

## 📖 Project Status

**Status:** Working Prototype

Algebra Insight demonstrates an explainable approach to detecting algebraic errors through mathematical verification and AI-assisted educational explanations.

---

## 📜 License

This project is developed for educational and research purposes.

A license can be added to define permissions for reuse and distribution.

---

<p align="center">
  <strong>Algebra Insight</strong><br>
  Understand the mistake. Improve the learning.
</p>
